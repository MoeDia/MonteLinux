/* Unit tests for monte-lights' pure parts: no device, no socket, no root. `make test`. */
#define MONTE_LIGHTS_TEST
#include "monte-lights.c"

static int fails, runs;
#define CHECK(cond) do { runs++; if (!(cond)) { fails++; fprintf(stderr, "FAIL %s:%d: %s\n", __FILE__, __LINE__, #cond); } } while (0)

static void test_scale(void)
{
    uint8_t out[3];
    scale(COLOUR, LEVEL_PCT, out);
    CHECK(out[0] == 122 && out[1] == 58 && out[2] == 16);      /* #f37420 at 50 %: 0x7a 0x3a 0x10 */
    scale(COLOUR, 100, out);
    CHECK(out[0] == 0xf3 && out[1] == 0x74 && out[2] == 0x20);
    scale(COLOUR, 0, out);
    CHECK(!lit(out));
    scale(COLOUR, 250, out);                                   /* clamped to 100 % */
    CHECK(out[0] == 0xf3);
}

static void test_msi(void)
{
    uint8_t p[MSI_LEN], rgb[3] = {122, 58, 16}, off[3] = {0, 0, 0};
    memset(p, 0xee, sizeof p);
    msi_paint(p, rgb);
    for (size_t i = 0; i < sizeof MSI_ZONES; i++) {
        const uint8_t *z = p + MSI_ZONES[i];
        CHECK(z[0] == 1 && z[1] == 122 && z[2] == 58 && z[3] == 16 && z[4] == 40);
        CHECK(z[5] == 122 && z[6] == 58 && z[7] == 16 && z[8] == 0x80);
    }
    CHECK(p[0] == 0xee && p[10] == 0xee && p[183] == 0xee);    /* the rest kept as the board gave it */
    CHECK(p[184] == 0);                                        /* never a flash save */
    msi_paint(p, off);
    CHECK(p[1] == 0 && p[174] == 0 && p[175] == 0);
}

static void test_k617(void)
{
    uint8_t f[K617_LEN], rgb[3] = {1, 2, 3};
    k617_frame(f, rgb);
    CHECK(f[0] == 0x08 && f[1] == 0x0a && f[2] == 0x7a && f[3] == 0x01);
    CHECK(f[4] == 1 && f[5] == 2 && f[6] == 3);
    CHECK(f[4 + 95 * 3] == 1 && f[6 + 95 * 3] == 3);
    CHECK(f[4 + 96 * 3] == 0 && f[K617_LEN - 1] == 0);
}

static void test_gpu(void)
{
    uint8_t p[GPU_LEN], rgb[3] = {122, 58, 16}, off[3] = {0, 0, 0}, big[GPU_LEN + 1] = {0};
    gpu_zone_packet(p, GPU_LOGO, rgb);
    const uint8_t want[] = {0x12, 0x01, 0x01, 0x01, 0x0a, 122, 58, 16, 0x00, 3, 0x00};
    CHECK(!memcmp(p, want, sizeof want));
    CHECK(p[11] == 0 && p[63] == 0);
    gpu_zone_packet(p, 0, off);
    CHECK(p[2] == 0x00 && p[9] == 0);
    CHECK(gpu_packet(p, big, sizeof big) == -1);               /* audit fix: no overflow */
    CHECK(feature_set(-1, big, REPORT_MAX + 1) == -1);         /* audit fix: refused before the copy */
}

static void test_disp(void)
{
    uint8_t f[DISP_LEN];
    disp_frame(f, 45);
    CHECK(f[0] == 0x07 && f[1] == 0xff && f[2] == 0xff && f[3] == 0 && f[4] == 4 && f[5] == 5 && f[6] == 0);
    disp_frame(f, 102);
    CHECK(f[3] == 1 && f[4] == 0 && f[5] == 2);
    disp_frame(f, 5000);
    CHECK(f[3] == 9 && f[4] == 9 && f[5] == 9);
    disp_frame(f, -1);
    CHECK(f[3] == DISP_BLANK && f[4] == DISP_BLANK && f[5] == DISP_BLANK && f[63] == 0);
}

static void test_temp(void)
{
    CHECK(temp_parse("45250\n") == 45);
    CHECK(temp_parse("45500") == 46);
    CHECK(temp_parse("0\n") == 0);
    CHECK(temp_parse("-5000\n") == 0);
    CHECK(temp_parse("") == -1);
    CHECK(temp_parse("abc") == -1);
    CHECK(temp_parse("45x") == -1);
    CHECK(temp_parse("999999999") == -1);
    int avg = -1;
    CHECK(temp_smooth(&avg, 40) == 40);
    CHECK(temp_smooth(&avg, 80) == 50);                        /* a quarter of the way */
    for (int i = 0; i < 40; i++)
        temp_smooth(&avg, 80);
    CHECK(temp_smooth(&avg, 80) == 80);
}

static void test_req(void)
{
    CHECK(req_parse("on") == REQ_ON && req_parse("off") == REQ_OFF && req_parse("status") == REQ_STATUS);
    CHECK(req_parse("sleep") == REQ_SLEEP && req_parse("wake") == REQ_WAKE);
    CHECK(req_parse("") == REQ_NONE && req_parse("daemon") == REQ_NONE && req_parse("onn") == REQ_NONE);
}

int main(void)
{
    (void)client;           /* the entry points: built, not run, here */
    (void)daemon_run;
    test_scale();
    test_msi();
    test_k617();
    test_gpu();
    test_disp();
    test_temp();
    test_req();
    printf("%d checks, %d failed\n", runs, fails);
    return fails != 0;
}
