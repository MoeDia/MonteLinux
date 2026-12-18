# What do CachyOS and Omarchy do to make a Linux desktop fast, and which of it can a Void Linux desktop use with only official packages and config files? (18 Dec 2026)

**Evidence legend:** **[fetched]** page or file opened and read. **[snippet]** search result only, not opened.

Sources were read on 18 Dec 2026 at these revisions: `CachyOS/CachyOS-Settings` commit 984681c (7 Dec 2026), `CachyOS/linux-cachyos` commit 4f3651a (18 Dec 2026), `omacom/omarchy` (the old `basecamp/omarchy` link redirects here) branch `quattro` commit b7e2b60 (18 Dec 2026), `omacom/omarchy-pkgs` `pkgbuilds/linux-omarchy` (last change 18 Dec 2026), `void-linux/void-packages` commit a163c12 (18 Dec 2026).

The Void system being compared: `linux6.18` (6.18.68), CONFIG_HZ=1000, PREEMPT_DYNAMIC booted with `preempt=full`, `mitigations=off split_lock_detect=off nowatchdog nmi_watchdog=0`, amd-pstate EPP `performance`, lz4 host-only dracut, ext4 noatime, tmpfs /tmp, fstrim at boot, `vm.max_map_count=1048576`, PipeWire real-time, no zram, no gamemode.

## Takeaway

Most of what makes CachyOS and Omarchy fast is their own kernel and rebuilt packages. Void can't use those without compiling. The machine already has the free kernel-level wins (1000 Hz, full preemption, watchdogs off, split-lock off, EPP performance), and goes further than both on CPU mitigations. What's left, ranked by likely real gain:

1. **NTSYNC: already working, nothing to do.** Void's 6.18 kernel has it built in (`CONFIG_NTSYNC=y`), the device is world-readable (mode 0666), and Proton 11 uses it by default. Check with `ls -l /dev/ntsync`. This is the main Wine/Proton gain that both distros add.
2. **Bigger Mesa shader cache** (`MESA_SHADER_CACHE_MAX_SIZE=12G`; Mesa's default is 1 GB). This can mean fewer shader-compile stutters in big games. It costs disk space only.
3. **Cap dirty write-back** (Omarchy: `vm.dirty_bytes=268435456`, `vm.dirty_background_bytes=67108864`; CachyOS: `vm.dirty_ratio=10`, `vm.dirty_background_ratio=3`). This gives fewer stalls while Steam installs or updates games. It's a plain sysctl file and easy to undo.
4. **sched-ext schedulers** (Void packages `scx` and `scx-loader`, version 1.1.3): try `scx_lavd` or `scx_bpfland`. **This only works after switching to Void's `linux7.3` kernel**, because `linux6.18` is built without `CONFIG_SCHED_CLASS_EXT`. The gain is mainly steadier 1% lows when something else loads the CPU during a game. Measure it before keeping it. If the scheduler fails, the kernel falls back to the normal scheduler.
5. **Small, cheap extras:** `vm.vfs_cache_pressure=50`, THP `defrag=defer+madvise`, `vm.watermark_boost_factor=0`, BBR with fq, and `usbcore.autosuspend=-1` if a USB mouse or keyboard lags after idle. Each is cheap, but none is likely to be measurable in games.
6. **Can't apply on Void without custom builds:** BORE, ADIOS, the -O3/LTO/AutoFDO/Propeller kernels, the x86-64-v3/v4/znver4 package repos and proton-cachyos. **ananicy-cpp** isn't packaged for Void. **zram, systemd-oomd and gamemode** are excluded by the owner or need systemd. **pci-latency and irqbalance** are mostly placebo here.

## Cited Findings

### A. CachyOS kernel (linux-cachyos)

1. **Scheduler choice.** The default `linux-cachyos` package uses EEVDF. `-bore`, `-deckify`, `-hardened`, `-rt-bore` and (per the wiki) `-lts` use **BORE** ("Burst-Oriented Response Enhancer … Interactive workloads & gaming"). `-bmq` uses **BMQ**, which has no sched-ext support. — https://github.com/CachyOS/linux-cachyos (README) [fetched]; https://wiki.cachyos.org/features/kernel/ [fetched]
2. **Compiler.** The default kernel is built with "Clang Thin LTO with AutoFDO + Propeller profile-guided optimizations". The scheduler-specific packages are "GCC-compiled builds without LTO". GCC builds add `-fivopts -fmodulo-sched`. The PKGBUILD defaults are `_cc_harder=yes` ("Enable KBUILD_CFLAGS -O3"), `_use_llvm_lto=thin`, and `_processor_opt` empty (= native when you build it yourself). Packages come in `x86-64`, `x86-64-v3`, `x86-64-v4` and `znver4` builds. — https://github.com/CachyOS/linux-cachyos (README and `linux-cachyos/PKGBUILD`) [fetched]
3. **AutoFDO claims.** The AutoFDO blog post gives **no numbers**. It says "can further improve", and its results are only in an image album. It needs Zen 3 EPYC with BRS, or Zen 4/5. — https://cachyos.org/blog/2411-kernel-autofdo/ [fetched]
4. **Timer, preemption, tick, THP.** PKGBUILD defaults: `_HZ_ticks=1000`, `_tickrate=full` (NO_HZ_FULL), `_preempt=full` ("Lazy … In practice, this doesn't seem to perform well"), `_hugepage=always` (THP always at build time), `_per_gov=no`, `_tcp_bbr3=no`. The server variant uses 300 Hz with no preemption. — https://github.com/CachyOS/linux-cachyos/blob/master/linux-cachyos/PKGBUILD [fetched]; https://wiki.cachyos.org/features/kernel/ [fetched]
5. **Patch topics** (Linux 7.1 base per the README; the PKGBUILD shows 7.3.9): `bbr3`, `cachy` (CONFIG_CACHY "Cachy Sauce"), `drm-fair` (GPU scheduling that favours interactive clients), `mglru`, `preempt-ipi`, `sched-cluster`, `vmalloc-free`, plus the **POC Selector** v2.6.3 idle-CPU picker, the **ADIOS** v3.2.0 I/O scheduler, amd-pstate preferred-core work, "sched/wait LIFO accept()", "Prefer the previous CPU for task wakeups", and HDMI VRR on AMD. — https://github.com/CachyOS/linux-cachyos (README) [fetched]
6. **Mitigations.** The shipped base config has `CONFIG_CPU_MITIGATIONS=y`, and CachyOS-Settings adds no `mitigations=off`. CachyOS leaves CPU mitigations on. — `linux-cachyos/config` in https://github.com/CachyOS/linux-cachyos [fetched]; https://github.com/CachyOS/CachyOS-Settings [fetched]

### B. CachyOS system settings (CachyOS-Settings package 1.4.9)

7. **Dependencies.** `cachyos-settings` pulls in `zram-generator`, `ananicy-cpp` and `cachyos-ananicy-rules`. `power-profiles-daemon` is optional (used by `game-performance`). — https://github.com/CachyOS/CachyOS-PKGBUILDS/blob/master/cachyos-settings/PKGBUILD [fetched]
8. **sysctl** (`usr/lib/sysctl.d/70-cachyos-settings.conf`): `vm.swappiness=100`, `vm.vfs_cache_pressure=50`, `vm.dirty_ratio=10`, `vm.dirty_background_ratio=3`, `vm.page-cluster=0`, `kernel.nmi_watchdog=0`, `kernel.unprivileged_userns_clone=1`, `kernel.printk=3 3 3 3`, `kernel.kptr_restrict=2`, `net.core.netdev_max_backlog=4096`, `fs.file-max=2097152`, `kernel.sysrq=1`. — https://github.com/CachyOS/CachyOS-Settings [fetched]
9. **I/O schedulers** (`60-ioschedulers.rules`): rotational `sd*` gets `bfq`. Non-rotational `sd*`/`mmcblk*` gets `mq-deadline`. NVMe gets `none`. ADIOS is opt-in only: the wiki says it "is not yet considered stable enough to be the default" and could cause lockups in edge cases. — https://github.com/CachyOS/CachyOS-Settings [fetched]; https://wiki.cachyos.org/configuration/general_system_tweaks/ [fetched]
10. **Per-device write-back caps** (`61-writeback-limits.rules`): removable disks, HDDs and SD/eMMC get `bdi/strict_limit=1` and `bdi/max_bytes=268435456` (256 MiB). USB disks get 16 MiB. — https://github.com/CachyOS/CachyOS-Settings [fetched]
11. **THP** (`tmpfiles.d/thp.conf`): `/sys/kernel/mm/transparent_hugepage/defrag = defer+madvise` ("Improve performance for applications that use tcmalloc"). — https://github.com/CachyOS/CachyOS-Settings [fetched]
12. **zram:** `zram-size = ram`, `compression-algorithm = zstd`, `swap-priority = 100`. A udev rule sets `vm.swappiness=150` and turns zswap off when zram0 starts. — https://github.com/CachyOS/CachyOS-Settings [fetched]
13. **Watchdogs and modules:** `blacklist iTCO_wdt`, `sp5100_tco` ("Required for Ryzen cpus") and `wdat_wdt`. `modules-load.d/ntsync.conf` loads `ntsync`. `amdgpu si_support=1 cik_support=1` (only for old GCN 1/2 cards). — https://github.com/CachyOS/CachyOS-Settings [fetched]
14. **Audio and latency:** `@audio - rtprio 99`, `@audio - nice -11`. The rtc0, hpet and `/dev/cpu_dma_latency` devices are group `audio`. `pci-latency` sets every PCI device's latency timer to 20 and sound cards to 80. `snd_hda_intel` power saving is turned off on AC. SATA link power is set to `max_performance`. HDDs get `hdparm -B 254 -S 0`. — https://github.com/CachyOS/CachyOS-Settings [fetched]
15. **systemd-only pieces:** `DefaultLimitNOFILE=2048:2097152`, journal `SystemMaxUse=50M`, a systemd-oomd per-slice generator, and the `game-performance` wrapper (`powerprofilesctl launch -p performance`). — https://github.com/CachyOS/CachyOS-Settings [fetched]; https://wiki.cachyos.org/configuration/gaming/ [fetched]
16. **sched-ext on CachyOS:** schedulers include `scx_lavd` (gaming/low latency: `--performance`), `scx_bpfland`, `scx_flash`, `scx_cosmos`, `scx_p2dq` (gaming: `--task-slice true -f --sched-mode performance`) and others, run through `scxctl` or `scx_loader`. The wiki warns: "ananicy-cpp can cause problems … try disabling it". scx_lavd is "still under development". Flags "may change". — https://wiki.cachyos.org/configuration/sched-ext/ [fetched]
17. **Optimized repositories:** x86-64-v3, x86-64-v4 and znver4 repos are rebuilt Arch packages. The wiki claims "5%-20% performance uplift compared to x86-64" for v3, names no compiler flags, and says PGO, LTO and BOLT are used "selectively". — https://wiki.cachyos.org/features/optimized_repos/ [fetched]
18. **Gaming guide:** Proton-CachyOS is recommended. NTSync is "on by default" (`PROTON_NO_NTSYNC=1` disables it). The guide recommends `MESA_SHADER_CACHE_MAX_SIZE=12G` for AMD and advises turning Steam shader pre-caching off *when using Proton-CachyOS/GE/EM*. GameMode must not be combined with ananicy-cpp. — https://wiki.cachyos.org/configuration/gaming/ [fetched]
19. **AMD power tips:** amd-pstate `active` (EPP) is the default mode. EPP options are `performance`, `balance_performance`, `balance_power` and `power`. `rcutree.enable_rcu_lazy=1` is presented as a power saving that may cost a little performance. — https://wiki.cachyos.org/configuration/general_system_tweaks/ [fetched]

### C. Omarchy

20. **Own kernel since the 2026 releases:** `linux-omarchy` 7.3.8, "BORE CPU scheduler, ADIOS I/O scheduler". Config: `CONFIG_SCHED_BORE=y`, `CONFIG_CC_OPTIMIZE_FOR_PERFORMANCE_O3=y`, `CONFIG_LTO_NONE=y`, `CONFIG_HZ=1000`, `CONFIG_PREEMPT=y` (full), `CONFIG_NO_HZ_FULL=y`, `CONFIG_SCHED_CLASS_EXT=y`, `CONFIG_TRANSPARENT_HUGEPAGE_ALWAYS=y` (switched to madvise at boot, see 23), `CONFIG_NTSYNC=m`, `CONFIG_MQ_IOSCHED_ADIOS=m`, `CONFIG_CPU_MITIGATIONS=y`. About 200 patches are applied, mostly hardware fixes, plus scheduler fixes, an amd-pstate CAS patch and `futex-wait-multiple`. Separate `-eevdf` and `-muqss` variants also exist. — https://github.com/omacom/omarchy-pkgs/tree/master/pkgbuilds/linux-omarchy (PKGBUILD, config.x86_64) [fetched]
21. **Kernel command line:** `quiet splash loglevel=0 systemd.show_status=false rd.udev.log_level=0 vt.global_cursor_default=0 initramfs_async=0 systemd.tty.term.console=dumb`. There's **no** `mitigations=off`. — `etc/limine-entry-tool.d/omarchy-defaults.conf` in https://github.com/omacom/omarchy [fetched]
22. **sysctl:** `net.core.default_qdisc=fq`, `net.ipv4.tcp_congestion_control=bbr`, `net.ipv4.tcp_mtu_probing=1`, `vm.swappiness=60` (100 at ≤16 GiB), `vm.page-cluster=0`, `vm.watermark_boost_factor=0`, `vm.watermark_scale_factor=125` (lowered to 50/25/10 above 16/32/64 GiB), `vm.dirty_background_bytes=67108864`, `vm.dirty_bytes=268435456`, `vm.dirty_writeback_centisecs=1500`, `kernel.split_lock_mitigate=0`, `vm.stat_interval=10`, `net.ipv4.tcp_slow_start_after_idle=0`, `net.ipv4.tcp_notsent_lowat=131072`, `net.core.rmem_max=net.core.wmem_max=16777216`, `net.ipv4.tcp_wmem=4096 16384 16777216`, `kernel.nmi_watchdog=0`, `fs.inotify.max_user_watches=524288`. — `etc/sysctl.d/*.conf`, `install/hardware/low-memory.sh` in https://github.com/omacom/omarchy [fetched]
23. **THP:** `enabled=madvise`, `defrag=defer`, `khugepaged/defrag=0`, so that "sparse heap allocations across the desktop shell, compositor, and small daemons" aren't inflated into 2 MiB pages. — `etc/tmpfiles.d/omarchy-thp.conf` [fetched]
24. **I/O:** `kyber` for `sd*|mmcblk*|vd*`. NVMe is deliberately left on the kernel default because "Kyber throttles parallel NVMe queue depth". NVMe APST latency tolerance is capped at 15000 µs to avoid "PS4's 50-100ms wake stalls". — `etc/udev/rules.d/60-omarchy-io-scheduler.rules`, `60-omarchy-nvme-tuning.rules` [fetched]
25. **Memory and OOM:** zram is `min(ram/2, 16384)` lzo-rle (full RAM zstd at ≤16 GiB), with zswap turned off. `session.slice` (compositor, PipeWire) gets `MemorySwapMax=0`, `MemoryMin=1G` and `CPUWeight=500`. systemd-oomd kills only within `app.slice` at 60% PSI for 10 s. earlyoom was rejected because it "fires only when free RAM *and* free swap are both under threshold". — `etc/systemd/...`, `default/systemd/...` in https://github.com/omacom/omarchy [fetched]
26. **Other:** `ntsync` is autoloaded. `usbcore autosuspend=-1`. power-profiles-daemon is set to performance on AC. `DefaultTimeoutStopSec=5s`. Journal is capped at 100M/32M. `NetworkManager-wait-online` is masked. — `install/config/ntsync.sh`, `etc/modprobe.d/omarchy-usb-autosuspend.conf`, `etc/tmpfiles.d/omarchy-power-profiles.conf`, `install/config/enable-services.sh` [fetched]

### D. Void Linux: what exists officially

27. **Kernels:** `linux` meta = 6.18, `linux-lts` = 6.12, `linux-mainline` = 7.3 ("for experts only"). `linux7.3` 7.3.9 is packaged. There's no BORE, CachyOS or Zen kernel package. — https://github.com/void-linux/void-packages/tree/master/srcpkgs (templates `linux`, `linux-mainline`, `linux7.3`, srcpkgs listing) [fetched]
28. **linux6.18 x86_64 config:** `CONFIG_HZ=1000`, `CONFIG_PREEMPT_VOLUNTARY=y` + `CONFIG_PREEMPT_DYNAMIC=y`, `CONFIG_NO_HZ_FULL=y`, **`# CONFIG_SCHED_CLASS_EXT is not set`**, **`CONFIG_NTSYNC=y`**, `CONFIG_TRANSPARENT_HUGEPAGE_MADVISE=y`, `CONFIG_LRU_GEN_ENABLED=y`, `CONFIG_SCHED_AUTOGROUP=y`, `CONFIG_TCP_CONG_BBR=m`, `CONFIG_IOSCHED_BFQ=y`, `CONFIG_MQ_IOSCHED_KYBER=y`, `CONFIG_ZSWAP_DEFAULT_ON` unset, `CONFIG_LTO_NONE=y`, `CONFIG_X86_AMD_PSTATE_DEFAULT_MODE=3` (active/EPP). — `srcpkgs/linux6.18/files/x86_64-dotconfig` [fetched]
29. **linux7.3 x86_64 config:** `CONFIG_SCHED_CLASS_EXT=y`, `CONFIG_PREEMPT=y` (full by default), `CONFIG_HZ=1000`, `CONFIG_NTSYNC=y`. — `srcpkgs/linux7.3/files/x86_64-dotconfig` [fetched]
30. **sched-ext on Void:** PR #59190 "SCHED_CLASS_EXT enablement" (merged 13 Mar 2026) turned it on from linux6.19 onward and added packages **`scx`** (1.1.3, "Sched_ext schedulers and tools", x86_64/aarch64) and **`scx-loader`** (1.1.3, D-Bus loader, runit service `scx-loader`, needs dbus + polkit). `scx` installs `/etc/runit/core-services/00-pseudofs-scx.sh`, which mounts debugfs. The `scx-loader` runit script exits if `/sys/kernel/sched_ext` is missing. — https://github.com/void-linux/void-packages/pull/59190 [fetched]; `srcpkgs/scx`, `srcpkgs/scx-loader` [fetched]
31. **Packaged on Void:** `irqbalance` 1.9.4, `zramen` 1.0.1, `power-profiles-daemon` 0.30, `gamemode` 1.8.2, `earlyoom` 1.9.0, `preload` 0.6.4, `schedtool`, `cpupower`, `hdparm`, `pciutils`, `wine` 11.23, `mesa` 26.2.8, `protonplus`, `protontricks`. **Not packaged:** `ananicy-cpp`, `ananicy`, `zram-generator`, `tuned`, `uresourced`, `nohang`. — void-packages srcpkgs listing (15,162 entries) [fetched]
32. **NTSYNC device permission:** upstream `drivers/misc/ntsync.c` (v6.18) registers the misc device with `.mode = 0666`. Neither eudev nor systemd ships a separate ntsync rule. — https://github.com/torvalds/linux/blob/v6.18/drivers/misc/ntsync.c [fetched]
33. **Proton uses ntsync by default:** the Proton README lists `PROTON_NO_NTSYNC` ("Do not use ntsync") as the opt-out, and marks `PROTON_NO_ESYNC` as "Obsoleted in Proton 11.0". The latest release is proton-11.0-3 (24 Nov 2026). — https://github.com/ValveSoftware/Proton [fetched]
34. **Default I/O scheduler logic (kernel 6.18):** "For single queue devices, default to using mq-deadline. If we have multiple queues … default to 'none'." — https://github.com/torvalds/linux/blob/v6.18/block/elevator.c [fetched]
35. **sched-ext safety:** "detection of any internal error including stalled runnable tasks aborts the BPF scheduler and reverts all tasks back to the fair-class scheduler". `SysRq-S` does the same. — https://github.com/torvalds/linux/blob/v6.18/Documentation/scheduler/sched-ext.rst [fetched]
36. **Mesa shader cache default:** "if unset, a maximum size of 1GB will be used". — https://docs.mesa3d.org/envvars.html [fetched]

### E. Independent measurements

37. Phoronix, "Arch Linux vs. CachyOS vs. Omarchy 4.5 Performance Benchmarks" (Nov 2026): CachyOS was fastest overall on a Threadripper 9980X workstation, but **Arch won every GravityMark graphics test** (OpenGL, Vulkan, Vulkan RT). — https://www.phoronix.com/review/cachyos-omarchy-benchmarks [snippet; page returned 403]
38. Phoronix x86-64-v3/v4 repo test (Feb 2024): gains were "ever so slight" for RawTherapee and librsvg, and larger for GNU Radio. — https://www.phoronix.com/review/cachyos-x86-64-v3-v4 [snippet]
39. scx_lavd gaming claims come mostly from its author's team (Igalia, Changwoo Min). Phoronix reported "better or similar" average FPS and 1% lows compared with EEVDF, and LWN reported "consistently … higher frame rates … with fewer stutters". — https://phoronix.com/news/LAVD-Scheduler-Linux-Gaming [snippet]; https://lwn.net/Articles/1097209/ [snippet]

## Per-technique verdict for this Void desktop

| Technique (source) | On Void with official packages? | Cost / risk | Likely real gain here |
|---|---|---|---|
| NTSYNC (both) | **Yes, already active**: built into linux6.18, /dev/ntsync is 0666, Proton 11 uses it (27–33) | None | Real for Proton games. Already have it |
| 1000 Hz, full preemption (both) | Already set (28) | — | Already have it |
| nmi_watchdog=0, watchdog blacklist (both) | Already set; `sp5100_tco` blacklist would be one modprobe.d line | None | Placebo for FPS. The blacklist saves a module load |
| split_lock_mitigate=0 (Omarchy) | Already covered by `split_lock_detect=off` | — | Already have it |
| mitigations=off | Already set; **neither distro does this** (6, 20, 21) | Security trade-off already accepted by owner | Already have it |
| amd-pstate EPP performance (CachyOS tip, Omarchy on AC) | Already set | — | Already have it |
| sched-ext `scx_lavd`/`scx_bpfland` (CachyOS) | **Only on `linux7.3`** (`linux-mainline`); not on linux6.18 (28–30) | Moves to a newer, "experts only" kernel series; needs debugfs + D-Bus + polkit for the loader; schedulers change flags often; falls back to EEVDF if they fail (35) | Possible gain in 1% lows when the CPU is shared with background load. Not proven independently. Measure |
| BORE scheduler (both) | **No**: needs a patched kernel (1, 20, 27) | Custom kernel build | n/a |
| ADIOS I/O scheduler (both kernels) | **No**: out-of-tree patch (5, 20) | Custom kernel; CachyOS itself calls it not yet stable | n/a |
| -O3, Thin LTO, AutoFDO, Propeller kernel (CachyOS; Omarchy -O3) | **No** (2, 3, 20) | Custom kernel | No published numbers from CachyOS (3) |
| x86-64-v3/v4/znver4 repos (CachyOS) | **No**: Void ships one baseline x86_64 build | Would mean rebuilding everything locally | Small for games (37, 38) |
| proton-cachyos (CachyOS) | Not an official package; it's a patched app (excluded by scope) | — | n/a |
| ananicy-cpp + rules (CachyOS) | **Not packaged** (31) | CachyOS's own wiki lists conflicts with scx and gamemode (16, 18) | n/a |
| zram (both) | `zramen` exists (31), but the owner chose no zram | — | Only matters when RAM runs out |
| systemd-oomd + slices, CPUWeight=500 for compositor (Omarchy) | **No**: systemd-only. `earlyoom` exists (31), but Omarchy argues it fires too late with swap (25) | — | Only matters when RAM runs out |
| Dirty write-back caps (both) | **Yes**: one sysctl.d file (Omarchy bytes, or CachyOS ratios) | Slightly lower peak write throughput | Small but real during big Steam downloads, updates or copies |
| `vm.vfs_cache_pressure=50` (CachyOS) | Yes: sysctl | Slightly more RAM held in cache | Small |
| `vm.page-cluster=0`, `swappiness` (both) | Yes, but only matters with swap | None | Nothing without swap |
| `vm.watermark_boost_factor=0`, `watermark_scale_factor` (Omarchy) | Yes: sysctl | None notable | Small; only near memory pressure |
| THP `defrag=defer+madvise` (CachyOS) or `defer` + khugepaged defrag 0 (Omarchy) | Yes: one boot-time write (rc.local or a runit core-service) | None notable | Small. Void already defaults THP to madvise (28) |
| I/O scheduler udev rules (both) | Yes: `bfq`, `kyber` and `mq-deadline` are all built in (28) | None | NVMe is already `none` and a SATA SSD already `mq-deadline` by kernel default (34), so the rules do nothing unless there's an HDD (→ bfq) |
| Per-device write-back caps for USB/HDD (CachyOS) | Yes: udev rule | None | Only helps with USB sticks or HDDs |
| BBR + fq, TCP buffer sysctls (Omarchy) | Yes: `tcp_bbr` is a module in Void's kernel (28) | None notable | Negligible for wired gaming; helps upload bufferbloat |
| `usbcore.autosuspend=-1` (Omarchy) | Yes: modprobe.d or cmdline | A little more idle power | Only if a USB input device lags after idle |
| NVMe APST latency cap (Omarchy) | Yes: udev rule or `nvme_core.default_ps_max_latency_us` | Slightly more idle power | Situational: avoids rare wake stalls |
| `MESA_SHADER_CACHE_MAX_SIZE=12G` (CachyOS) | Yes: environment variable | Disk space | Real for big games that outgrow 1 GB (36) |
| pci-latency script (CachyOS) | Possible (`pciutils` is packaged) | Writes to every PCI device | Placebo on PCIe hardware (see Inferences) |
| audio rtprio/nice limits, hpet/rtc group (CachyOS) | Already covered by PipeWire RT via `_pipewire` | — | Already have it |
| SATA ALPM max_performance, hdparm (CachyOS) | Yes: udev + `hdparm` | More power | Only for SATA disks |
| irqbalance (neither ships it) | Packaged (31) | Can move GPU/NVMe interrupts unpredictably | No expected gain on one desktop CPU |
| game-performance / power-profiles-daemon (both) | `power-profiles-daemon` is packaged (31) | Extra D-Bus daemon | None: EPP is already pinned to performance |
| `rcutree.enable_rcu_lazy=1` (CachyOS, power) | Kernel cmdline | Can cost performance | Not wanted on a performance desktop |

## Inferences

- **Most of the remaining gap is kernel compilation, not configuration.** Both distros now ship their own kernels (BORE, -O3, and on CachyOS also LTO/AutoFDO/Propeller). The only official-package way to get scheduler improvements on Void is sched-ext on `linux7.3`. This is an inference from findings 1, 2, 20, 27 and 30.
- **Void's stock kernel already matches the distros on the basics.** It has 1000 Hz, NO_HZ_FULL and PREEMPT_DYNAMIC (full with `preempt=full`, full by default on 7.3), the same settings CachyOS and Omarchy choose (4, 20, 28, 29).
- **The system is more aggressive than both distros on security trade-offs.** `mitigations=off` is not used by either distro (6, 21). It's the single biggest CPU-side setting already applied, and neither distro reports a figure for it, so its size on this CPU is unknown.
- **pci-latency is probably placebo here.** The PCI latency timer is a conventional-PCI bus setting, and PCIe devices don't use it. Every audio and GPU device on a Ryzen + RX 9060 XT board is PCIe. This comes from general PCIe knowledge and wasn't checked against the spec in this session.
- **glibc already picks AVX2 versions of its hot string and memory routines at run time** (IFUNC/hwcaps), so the libc part of an x86-64-v3 rebuild is partly there already. This is general knowledge and wasn't re-checked in this session.
- **Dirty-page caps help desktops with lots of RAM most.** At 10%/20% of, say, 32 GB, several GB can pile up and flush in one burst. Omarchy's fixed 64M/256M bounds that. The exact RAM size of this machine isn't recorded here.
- **The Phoronix graphics result (37) suggests the distro's tuning barely moves GPU-bound game FPS.** CachyOS's advantages show up in CPU-heavy work. On a 1080p/144 Hz setup with an RX 9060 XT, games may be CPU-bound at high FPS, so scheduler and frame-time consistency (sched-ext) is the more plausible place for any gain than compiler flags.
- **Mesa cache limit vs Steam's own cache:** Steam keeps per-game shader caches in `steamapps/shadercache/<appid>`. Whether the 1 GB Mesa limit applies to each of those or only to non-Steam apps wasn't verified, so the size of gain 2 is uncertain.

## Gaps

- **No independent gaming benchmark** of BORE, sched-ext schedulers or the CachyOS repos on hardware like this (Zen + RDNA4, 1080p/144 Hz) was read. Phoronix pages returned HTTP 403 and only search snippets were seen (37–39). A local before/after with MangoHud frame-time logs would settle it.
- **Whether `scx` 1.1.3 works on Void's `linux7.3`** with the owner's Ryzen wasn't tested. The packages exist and the kernel option is on, but nothing was run.
- **CPU model and RAM size** aren't known. AutoFDO needs Zen 4/5 (3, irrelevant without a custom kernel). The memory-related values (watermarks, dirty limits) scale with RAM.
- **Whether a swap device exists at all** isn't stated. If there's none, every swappiness, page-cluster and zram item is moot.
- **Steam's handling of `MESA_SHADER_CACHE_MAX_SIZE`** inside its per-game shader cache directories wasn't checked.
- **The `linux-cachyos` README says Linux 7.1 while the PKGBUILD builds 7.3.9.** The README is out of date. Patch-topic names were taken from the README and may have changed.
- **The CachyOS README's CPU table** lists x86-64-v4 as "Haswell (2013+) / Excavator (2015+)", which looks like the v3 row moved down (v4 needs AVX-512). It wasn't used for any decision here.
- **The Void package list came from void-packages `srcpkgs` templates,** not from the binary repository index. A template existing normally means an x86_64 glibc binary is built, but `xbps-query -Rs scx` on the machine would confirm it.
