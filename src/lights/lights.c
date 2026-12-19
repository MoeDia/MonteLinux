/*
 * lights: every light in the PC steady Void green, and the cooler's display
 * showing the CPU temperature, while the monitor is on; all of it off while the monitor is off
 * or the PC sleeps. No fades, no animation, no cycling.
 *
 *   lights daemon        the service (/etc/sv/lights); owns every device
 *   lights on | off      the monitor came on / went off (lock's swayidle calls these)
 *   lights soon          the monitor goes off in 3 s: the cooler display needs the head start
 *   lights sleep | wake  zzz's hooks (/etc/zzz.d/{suspend,resume}/10-lights)
 *   lights status        what the service has found and shows
 *
 * The commands talk to the daemon over a seqpacket socket, SOCK below; it answers after the
 * devices took the change, one line per device, so the caller knows what acknowledged.
 *
 * Devices (all IDs are in DEVICES below, and only there in this file; the udev rule
 * 60-lights.rules repeats them because udev cannot read this table):
 *   MSI Mystic Light board   hidraw feature report 0x52, 185 bytes
 *   Redragon K617 keyboard   hidraw feature report, 382-byte live frame (interface 1)
 *   Gigabyte RX 9060 XT logo RGB controller at 0x75 on the card's "AMDGPU DM i2c OEM bus"
 *   cooler display 1a2c:4184 hidraw output report 07 ff ff d d d, every 200 ms (interface 1)
 * It never writes a device's flash: what a device shows before the service starts is its own stored effect.
 */
#define _GNU_SOURCE
#include <dirent.h>
#include <errno.h>
#include <fcntl.h>
#include <linux/hidraw.h>
#include <linux/i2c-dev.h>
#include <linux/i2c.h>
#include <poll.h>
#include <pthread.h>
#include <signal.h>
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/ioctl.h>
#include <sys/prctl.h>
#include <sys/socket.h>
#include <sys/stat.h>
#include <sys/un.h>
#include <time.h>
#include <unistd.h>

#define SOCK "/run/lights/sock"
#define DISP_MS 200                 /* the display's vendor software sends this often; slower, it shows 99 */
#define CARD_ZONE_MS 125            /* the card's controller takes about 8 writes a second */
#define SCAN_MS 2000                /* missing devices looked for this often */

/* Void green #478061 as LEDs show it: a screen's numbers sent to an LED look blue, so these
 * were matched by eye on the fans, the keyboard and the card */
static const uint8_t COLOUR[3] = {12, 64, 10};
static const uint8_t DARK[3] = {0, 0, 0};

/* ── the one device table ─────────────────────────────────────────────────────────── */
enum { DEV_MSI, DEV_K617, DEV_GPU, DEV_DISPLAY, NDEV };
static const struct device_id {
    const char *name;
    unsigned vid, pid;              /* USB ids (hidraw devices) */
    int iface;                      /* USB interface of the hidraw node */
    const char *i2c_bus;            /* I2C bus name (the card) */
    const char *sub_vendor, *sub_device; /* PCI subsystem ids of the card */
    uint16_t i2c_addr;
} DEVICES[NDEV] = {
    [DEV_MSI] = {"motherboard", 0x0DB0, 0x0076, 0, NULL, NULL, NULL, 0},
    [DEV_K617] = {"keyboard", 0x258A, 0x0049, 1, NULL, NULL, NULL, 0},
    [DEV_GPU] = {"card", 0, 0, -1, "AMDGPU DM i2c OEM bus", "0x1458", "0x2429", 0x75},
    [DEV_DISPLAY] = {"display", 0x1A2C, 0x4184, 1, NULL, NULL, NULL, 0},
};

/* ── pure parts (unit-tested in test.c) ───────────────────────────────────────────── */

static bool lit(const uint8_t rgb[3]) { return rgb[0] || rgb[1] || rgb[2]; }

/* Mystic Light: one colour per zone at these offsets of the 185-byte report; the rest of the
 * packet is kept as the board gave it. Byte 184 (save to flash) is always 0 here. */
#define MSI_LEN 185
static const uint8_t MSI_ZONES[] = {1, 11, 21, 31, 42, 74, 174};
static void msi_paint(uint8_t p[MSI_LEN], const uint8_t rgb[3])
{
    uint8_t effect = lit(rgb) ? 1 : 0;      /* 1 static, 0 off */
    for (size_t i = 0; i < sizeof MSI_ZONES; i++) {
        uint8_t *z = p + MSI_ZONES[i];
        z[0] = effect;
        memcpy(z + 1, rgb, 3);
        z[4] = 10 << 2;                     /* full brightness: the colour is the level */
        memcpy(z + 5, rgb, 3);
        z[8] = 0x80;                        /* custom colour */
    }
    p[MSI_LEN - 1] = 0;
}

/* K617 live frame: 382 bytes, header 08 0a 7a 01, then 96 RGB triplets */
#define K617_LEN 382
static void k617_frame(uint8_t f[K617_LEN], const uint8_t rgb[3])
{
    memset(f, 0, K617_LEN);
    f[0] = 0x08; f[1] = 0x0a; f[2] = 0x7a; f[3] = 0x01;
    for (int i = 0; i < 96; i++)
        memcpy(f + 4 + i * 3, rgb, 3);
}

/* Gigabyte controller: every write is 64 bytes (it ignores shorter ones), zero-padded */
#define GPU_LEN 64
#define GPU_ZONES 6
#define GPU_LOGO 3
static int gpu_packet(uint8_t p[GPU_LEN], const uint8_t *head, size_t n)
{
    if (n > GPU_LEN)
        return -1;
    memset(p, 0, GPU_LEN);
    memcpy(p, head, n);
    return 0;
}
static void gpu_zone_packet(uint8_t p[GPU_LEN], uint8_t zone, const uint8_t rgb[3])
{
    uint8_t mode = lit(rgb) ? 0x01 : 0x00;  /* static, off */
    const uint8_t h[] = {0x12, 0x01, mode, 0x01, 0x0a, rgb[0], rgb[1], rgb[2], 0x00, zone, 0x00};
    gpu_packet(p, h, sizeof h);
}

/* Cooler display: 64-byte output report 07, ff ff (display on), then three digits 0-9.
 * temp < 0 (off, or unknown): zeros after the 07. The display has no instant off: it keeps its
 * last digits and goes dark 3 s after the last temperature, whatever it is sent. */
#define DISP_LEN 64
static void disp_frame(uint8_t f[DISP_LEN], int temp)
{
    memset(f, 0, DISP_LEN);
    f[0] = 0x07;
    if (temp < 0)
        return;
    f[1] = f[2] = 0xff;
    if (temp > 999)
        temp = 999;
    f[3] = (uint8_t)(temp / 100);
    f[4] = (uint8_t)(temp / 10 % 10);
    f[5] = (uint8_t)(temp % 10);
}

/* hwmon temp*_input text (millidegrees) to whole degrees, rounded; -1 if not a number in range */
static int temp_parse(const char *s)
{
    char *end;
    errno = 0;
    long m = strtol(s, &end, 10);
    if (errno || end == s || (*end && *end != '\n') || m < -40000 || m > 200000)
        return -1;
    if (m < 0)
        return 0;
    return (int)((m + 500) / 1000);
}

/* Tctl jumps by several degrees between reads: a running average (a quarter each read) */
static int temp_smooth(int *avg_x4, int t)
{
    if (*avg_x4 < 0)
        *avg_x4 = t * 4;
    else
        *avg_x4 += t - (*avg_x4 + 2) / 4;
    return (*avg_x4 + 2) / 4;
}

/* "on" / "off" / … to a request code */
enum req { REQ_NONE, REQ_ON, REQ_OFF, REQ_SOON, REQ_SLEEP, REQ_WAKE, REQ_STATUS };
static enum req req_parse(const char *s)
{
    static const char *const words[] = {"", "on", "off", "soon", "sleep", "wake", "status"};
    for (int i = 1; i < (int)(sizeof words / sizeof words[0]); i++)
        if (!strcmp(s, words[i]))
            return (enum req)i;
    return REQ_NONE;
}

/* ── transports, every copy bounds-checked ─────────────────────────────────────────── */
#define REPORT_MAX 1100
static int feature_set(int fd, const uint8_t *buf, size_t n)
{
    uint8_t tmp[REPORT_MAX];        /* HIDIOCSFEATURE takes a non-const buffer */
    if (n == 0 || n > sizeof tmp)
        return -1;
    memcpy(tmp, buf, n);
    return ioctl(fd, HIDIOCSFEATURE(n), tmp) < 0 ? -1 : 0;
}
static int feature_get(int fd, uint8_t rid, uint8_t *buf, size_t n)
{
    if (n == 0 || n > REPORT_MAX)
        return -1;
    memset(buf, 0, n);
    buf[0] = rid;
    return ioctl(fd, HIDIOCGFEATURE(n), buf);
}
static int i2c_xfer(int fd, uint16_t addr, uint16_t flags, uint8_t *buf, uint16_t n)
{
    struct i2c_msg msg = {.addr = addr, .flags = flags, .len = n, .buf = buf};
    struct i2c_rdwr_ioctl_data rd = {.msgs = &msg, .nmsgs = 1};
    return ioctl(fd, I2C_RDWR, &rd) < 0 ? -1 : 0;
}
static bool hid_alive(int fd)
{
    struct hidraw_devinfo info;
    return ioctl(fd, HIDIOCGRAWINFO, &info) == 0;
}

static int slurp(const char *path, char *out, size_t n)
{
    int fd = open(path, O_RDONLY | O_CLOEXEC);
    if (fd < 0)
        return -1;
    ssize_t r = read(fd, out, n - 1);
    close(fd);
    if (r < 0)
        return -1;
    out[r] = 0;
    return (int)r;
}
/* snprintf that refuses to truncate */
static bool path(char *out, size_t n, const char *fmt, const char *arg)
{
    int r = snprintf(out, n, fmt, arg);
    return r > 0 && (size_t)r < n;
}

/* a hidraw node by its USB ids and interface (HID_PHYS ends in "input<iface>") */
static int hidraw_find(const struct device_id *d)
{
    char want[32], tail[16], buf[512], p[300];
    snprintf(want, sizeof want, "0003:%08X:%08X", d->vid, d->pid);
    snprintf(tail, sizeof tail, "input%d\n", d->iface);
    size_t tl = strlen(tail);
    DIR *dir = opendir("/sys/class/hidraw");
    if (!dir)
        return -1;
    int fd = -1;
    for (struct dirent *e; fd < 0 && (e = readdir(dir));) {
        if (strncmp(e->d_name, "hidraw", 6))
            continue;
        if (!path(p, sizeof p, "/sys/class/hidraw/%s/device/uevent", e->d_name)
                || slurp(p, buf, sizeof buf) < 0 || !strstr(buf, want))
            continue;
        char *phys = strstr(buf, "HID_PHYS=");
        char *end = phys ? strchr(phys, '\n') : NULL;
        if (!end || (size_t)(end + 1 - phys) < tl || strncmp(end + 1 - tl, tail, tl))
            continue;
        if (path(p, sizeof p, "/dev/%s", e->d_name))
            fd = open(p, O_RDWR | O_CLOEXEC | O_NONBLOCK);
    }
    closedir(dir);
    return fd;
}

/* ── the lights ───────────────────────────────────────────────────────────────────── */
static int fds[NDEV] = {-1, -1, -1, -1};
static const char *result[NDEV];    /* "ok", "missing", "failed": the last attempt's outcome */
static uint8_t msi_pkt[MSI_LEN];    /* the board's own packet, as read when it was opened */
static int card_todo;               /* card zones still to take card_rgb, one each CARD_ZONE_MS */
static uint8_t card_rgb[3];

static void let_go(int i)
{
    if (fds[i] >= 0)
        close(fds[i]);
    fds[i] = -1;
}

static int gpu_write(int fd, const uint8_t *head, size_t n)
{
    uint8_t p[GPU_LEN];
    if (gpu_packet(p, head, n))
        return -1;
    return i2c_xfer(fd, DEVICES[DEV_GPU].i2c_addr, 0, p, GPU_LEN);
}
/* the controller's own identity answer, checked before any other write: 01 (01|02) 01 xx */
static bool gpu_identified(int fd)
{
    const uint8_t ask[] = {0x10, 0x01};
    uint8_t got[4] = {0};
    return !gpu_write(fd, ask, sizeof ask) && !i2c_xfer(fd, DEVICES[DEV_GPU].i2c_addr, I2C_M_RD, got, sizeof got)
        && got[0] == 1 && (got[1] == 1 || got[1] == 2) && got[2] == 1;
}
static int gpu_find(void)
{
    const struct device_id *d = &DEVICES[DEV_GPU];
    char buf[128], p[300];
    DIR *dir = opendir("/sys/class/i2c-dev");
    if (!dir)
        return -1;
    int fd = -1;
    for (struct dirent *e; fd < 0 && (e = readdir(dir));) {
        if (strncmp(e->d_name, "i2c-", 4))
            continue;
        if (!path(p, sizeof p, "/sys/class/i2c-dev/%s/name", e->d_name) || slurp(p, buf, sizeof buf) < 0
                || strncmp(buf, d->i2c_bus, strlen(d->i2c_bus)))
            continue;
        if (!path(p, sizeof p, "/sys/class/i2c-dev/%s/device/../subsystem_vendor", e->d_name)
                || slurp(p, buf, sizeof buf) < 0 || strncmp(buf, d->sub_vendor, strlen(d->sub_vendor)))
            continue;
        if (!path(p, sizeof p, "/sys/class/i2c-dev/%s/device/../subsystem_device", e->d_name)
                || slurp(p, buf, sizeof buf) < 0 || strncmp(buf, d->sub_device, strlen(d->sub_device)))
            continue;
        if (!path(p, sizeof p, "/dev/%s", e->d_name))
            continue;
        fd = open(p, O_RDWR | O_CLOEXEC);
        if (fd >= 0 && !gpu_identified(fd)) {
            close(fd);
            fd = -1;
        }
    }
    closedir(dir);
    return fd;
}

static int light_open(int i)
{
    if (i == DEV_GPU)
        fds[i] = gpu_find();
    else
        fds[i] = hidraw_find(&DEVICES[i]);
    if (fds[i] >= 0 && i == DEV_MSI && feature_get(fds[i], 0x52, msi_pkt, MSI_LEN) != MSI_LEN)
        let_go(i);
    return fds[i];
}

static int light_send(int i, const uint8_t rgb[3])
{
    uint8_t f[K617_LEN];
    switch (i) {
    case DEV_MSI:
        msi_paint(msi_pkt, rgb);
        return feature_set(fds[i], msi_pkt, MSI_LEN);
    case DEV_K617:
        k617_frame(f, rgb);
        return feature_set(fds[i], f, K617_LEN);
    case DEV_GPU:           /* the logo now; the other zones follow, CARD_ZONE_MS apart */
        memcpy(card_rgb, rgb, 3);
        card_todo = GPU_ZONES;
        gpu_zone_packet(f, GPU_LOGO, rgb);
        return i2c_xfer(fds[i], DEVICES[DEV_GPU].i2c_addr, 0, f, GPU_LEN);
    }
    return -1;
}

/* the next of the card's other zones; true while more remain */
static bool card_step(void)
{
    if (card_todo <= 0 || fds[DEV_GPU] < 0)
        return card_todo = 0, false;
    card_todo--;
    if (card_todo != GPU_LOGO) {
        uint8_t p[GPU_LEN];
        gpu_zone_packet(p, (uint8_t)card_todo, card_rgb);
        if (i2c_xfer(fds[DEV_GPU], DEVICES[DEV_GPU].i2c_addr, 0, p, GPU_LEN)) {
            let_go(DEV_GPU);
            result[DEV_GPU] = "failed";
            card_todo = 0;
        }
    }
    return card_todo > 0;
}

/* every light to rgb: missing ones looked for first; a failing one is reopened once */
static void lights_apply(const uint8_t rgb[3])
{
    for (int i = 0; i < DEV_DISPLAY; i++) {
        result[i] = "missing";
        for (int attempt = 0; attempt < 2; attempt++) {
            if (fds[i] < 0 && light_open(i) < 0)
                break;
            if (light_send(i, rgb) == 0) {
                result[i] = "ok";
                break;
            }
            result[i] = "failed";
            let_go(i);
        }
    }
}

/* ── the cooler display: its own thread, a frame every DISP_MS ────────────────────── */
static pthread_mutex_t mu = PTHREAD_MUTEX_INITIALIZER;
static pthread_cond_t cv;           /* the word changed, or a frame went out */
static bool disp_on;                /* the word: show the temperature, or nothing */
static unsigned disp_req, disp_done;/* a change asked for / the frame that answered it */
static const char *disp_result = "missing";
static int disp_temp = -1;
static volatile sig_atomic_t stopping;

static int temp_fd = -1;
static int temp_read(void)
{
    if (temp_fd < 0) {
        DIR *d = opendir("/sys/class/hwmon");
        char buf[64], p[300];
        for (struct dirent *e; d && temp_fd < 0 && (e = readdir(d));) {
            if (strncmp(e->d_name, "hwmon", 5) || !path(p, sizeof p, "/sys/class/hwmon/%s/name", e->d_name))
                continue;
            if (slurp(p, buf, sizeof buf) >= 0 && !strncmp(buf, "k10temp", 7)
                    && path(p, sizeof p, "/sys/class/hwmon/%s/temp1_input", e->d_name))
                temp_fd = open(p, O_RDONLY | O_CLOEXEC);
        }
        if (d)
            closedir(d);
    }
    char buf[32];
    ssize_t r = temp_fd < 0 ? -1 : pread(temp_fd, buf, sizeof buf - 1, 0);
    if (r <= 0)
        return -1;
    buf[r] = 0;
    return temp_parse(buf);
}

static struct timespec after_ms(long ms)
{
    struct timespec t;
    clock_gettime(CLOCK_MONOTONIC, &t);
    t.tv_nsec += ms * 1000000L;
    t.tv_sec += t.tv_nsec / 1000000000L;
    t.tv_nsec %= 1000000000L;
    return t;
}

static void *display(void *unused)
{
    (void)unused;
    struct timespec now;
    time_t look_at = 0, read_at = 0;
    int avg = -1, shown = -1;
    uint8_t f[DISP_LEN];
    pthread_mutex_lock(&mu);
    for (;;) {
        bool on = disp_on && !stopping;
        unsigned req = disp_req;
        pthread_mutex_unlock(&mu);

        clock_gettime(CLOCK_MONOTONIC, &now);
        int fd = fds[DEV_DISPLAY];
        if (fd >= 0 && !hid_alive(fd))
            let_go(DEV_DISPLAY), fd = -1;
        if (fd < 0 && now.tv_sec >= look_at) {
            look_at = now.tv_sec + 2;
            fd = fds[DEV_DISPLAY] = hidraw_find(&DEVICES[DEV_DISPLAY]);
        }
        if (on && now.tv_sec >= read_at) {
            read_at = now.tv_sec + 1;
            int t = temp_read();
            shown = t < 0 ? -1 : temp_smooth(&avg, t);
        }
        if (!on)
            read_at = 0;            /* back on: a fresh reading at once */
        const char *res = "missing";
        if (fd >= 0) {
            disp_frame(f, on ? shown : -1);
            if (write(fd, f, DISP_LEN) == DISP_LEN)
                res = "ok";
            else
                res = "failed", let_go(DEV_DISPLAY);
        }

        pthread_mutex_lock(&mu);
        disp_result = res;
        disp_temp = on ? shown : -1;
        disp_done = req;
        pthread_cond_broadcast(&cv);
        if (stopping && !on)
            break;                  /* the last frame turned it off */
        struct timespec until = after_ms(DISP_MS);
        while (disp_req == req && !stopping && pthread_cond_timedwait(&cv, &mu, &until) == 0)
            ;
    }
    pthread_mutex_unlock(&mu);
    return NULL;
}

/* tell the display thread, then wait (up to 1 s) until its next frame went out */
static void display_set(bool on)
{
    pthread_mutex_lock(&mu);
    disp_on = on;
    unsigned req = ++disp_req;
    pthread_cond_broadcast(&cv);
    struct timespec until = after_ms(1000);
    while (disp_done != req && pthread_cond_timedwait(&cv, &mu, &until) == 0)
        ;
    pthread_mutex_unlock(&mu);
}

/* ── the daemon ───────────────────────────────────────────────────────────────────── */
static bool want_on = true, asleep;
static bool soon;                   /* the monitor is about to go off: only the display stops */

static void apply(void)
{
    bool on = want_on && !asleep;
    display_set(on && !soon);                /* first: its thread sends at once, the lights right after */
    lights_apply(on ? COLOUR : DARK);
}

static int report(char *out, size_t n)
{
    pthread_mutex_lock(&mu);
    const char *dr = disp_result;
    int t = disp_temp;
    pthread_mutex_unlock(&mu);
    int r = snprintf(out, n, "lights %s\n", asleep ? "off (asleep)" : want_on ? "on" : "off");
    for (int i = 0; i < DEV_DISPLAY && r > 0 && (size_t)r < n; i++)
        r += snprintf(out + r, n - (size_t)r, "%s %s\n", DEVICES[i].name, result[i]);
    if (r > 0 && (size_t)r < n)
        r += snprintf(out + r, n - (size_t)r, "display %s\ntemperature %d\n", dr, t);
    return r > 0 && (size_t)r < n ? r : -1;
}

static void on_term(int s) { (void)s; stopping = 1; }

static double boot_gap(void)
{
    struct timespec b, m;
    clock_gettime(CLOCK_BOOTTIME, &b);
    clock_gettime(CLOCK_MONOTONIC, &m);
    return (double)(b.tv_sec - m.tv_sec) + (double)(b.tv_nsec - m.tv_nsec) / 1e9;
}

static int daemon_run(void)
{
    prctl(PR_SET_NO_NEW_PRIVS, 1, 0, 0, 0);
    if (geteuid() == 0)
        fprintf(stderr, "lights: running as root; the service runs this as _lights\n");
    umask(007);                     /* the socket: rw for its group (wheel, from the directory) */

    int ls = socket(AF_UNIX, SOCK_SEQPACKET | SOCK_CLOEXEC, 0);
    struct sockaddr_un sa = {.sun_family = AF_UNIX};
    memcpy(sa.sun_path, SOCK, sizeof SOCK);
    unlink(SOCK);
    if (ls < 0 || bind(ls, (struct sockaddr *)&sa, sizeof sa) || listen(ls, 8)) {
        perror("lights: " SOCK);
        return 1;
    }

    struct sigaction sig = {.sa_handler = on_term};
    sigaction(SIGTERM, &sig, NULL);
    sigaction(SIGINT, &sig, NULL);
    signal(SIGPIPE, SIG_IGN);

    pthread_condattr_t ca;
    pthread_condattr_init(&ca);
    pthread_condattr_setclock(&ca, CLOCK_MONOTONIC);
    pthread_cond_init(&cv, &ca);
    for (int i = 0; i < NDEV; i++)
        result[i] = "missing";
    pthread_t th;
    if (pthread_create(&th, NULL, display, NULL)) {
        fprintf(stderr, "lights: no thread for the display\n");
        return 1;
    }

    apply();
    double gap = boot_gap();
    struct timespec now, next_scan = after_ms(SCAN_MS);
    while (!stopping) {
        struct pollfd pf = {.fd = ls, .events = POLLIN};
        int got = poll(&pf, 1, card_todo > 0 ? CARD_ZONE_MS : SCAN_MS);
        if (got > 0) {
            int c = accept4(ls, NULL, NULL, SOCK_CLOEXEC);
            char msg[16], out[512];
            ssize_t n = c < 0 ? -1 : recv(c, msg, sizeof msg - 1, 0);
            if (n > 0) {
                msg[n] = 0;
                msg[strcspn(msg, "\n")] = 0;
                enum req r = req_parse(msg);
                if (r != REQ_NONE && r != REQ_STATUS)
                    soon = r == REQ_SOON;
                if (r == REQ_ON || r == REQ_OFF)
                    want_on = r == REQ_ON;
                if (r == REQ_SLEEP)
                    asleep = true;
                if (r == REQ_WAKE) {    /* USB devices may have been renumbered: open everything anew */
                    asleep = false;
                    for (int i = 0; i < DEV_DISPLAY; i++)
                        let_go(i);
                }
                if (r == REQ_SOON)
                    display_set(false);
                else if (r != REQ_NONE && r != REQ_STATUS)
                    apply();
                int len = r == REQ_NONE ? snprintf(out, sizeof out, "error: unknown request\n") : report(out, sizeof out);
                if (len > 0)
                    send(c, out, (size_t)len, MSG_NOSIGNAL);
            }
            if (c >= 0)
                close(c);
        }
        if (card_todo > 0)
            card_step();

        /* a suspend without zzz's hooks (BOOTTIME ran ahead of MONOTONIC): reopen and resend */
        double g = boot_gap();
        bool resumed = g - gap > 1.0;
        gap = g;
        clock_gettime(CLOCK_MONOTONIC, &now);
        if (resumed || now.tv_sec > next_scan.tv_sec) {
            next_scan = after_ms(SCAN_MS);
            bool redo = resumed;
            for (int i = 0; i < DEV_DISPLAY; i++) {
                if (resumed || (i != DEV_GPU && fds[i] >= 0 && !hid_alive(fds[i])))
                    let_go(i);
                if (fds[i] < 0 && light_open(i) >= 0)
                    redo = true;    /* found (a replug): it gets the current state */
            }
            if (redo)
                apply();
        }
    }
    /* stopped (shutdown, sv down): everything off */
    lights_apply(DARK);
    pthread_mutex_lock(&mu);
    disp_on = false;
    disp_req++;
    pthread_cond_broadcast(&cv);
    pthread_mutex_unlock(&mu);
    pthread_join(th, NULL);
    unlink(SOCK);
    return 0;
}

/* ── the client ───────────────────────────────────────────────────────────────────── */
static int client(const char *word)
{
    int s = socket(AF_UNIX, SOCK_SEQPACKET | SOCK_CLOEXEC, 0);
    struct sockaddr_un sa = {.sun_family = AF_UNIX};
    memcpy(sa.sun_path, SOCK, sizeof SOCK);
    struct timeval tv = {.tv_sec = 5};
    if (s < 0 || setsockopt(s, SOL_SOCKET, SO_RCVTIMEO, &tv, sizeof tv)
            || connect(s, (struct sockaddr *)&sa, sizeof sa)) {
        fprintf(stderr, "lights: the service is not running (%s: %s)\n", SOCK, strerror(errno));
        return 1;
    }
    char out[512];
    ssize_t n;
    if (send(s, word, strlen(word), MSG_NOSIGNAL) < 0 || (n = recv(s, out, sizeof out - 1, 0)) <= 0) {
        fprintf(stderr, "lights: no answer from the service\n");
        close(s);
        return 1;
    }
    close(s);
    out[n] = 0;
    fputs(out, stdout);
    return strncmp(out, "error", 5) ? 0 : 1;
}

#ifndef LIGHTS_TEST
int main(int argc, char **argv)
{
    if (argc == 2 && !strcmp(argv[1], "daemon"))
        return daemon_run();
    if (argc == 2 && req_parse(argv[1]) != REQ_NONE)
        return client(argv[1]);
    fprintf(stderr, "usage: lights on | off | soon | status | sleep | wake | daemon\n");
    return 2;
}
#endif
