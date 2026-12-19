# This repo

The owner's own Void Linux system: an installer ISO (built with void-mklive), the files it puts
on the PC (`rootfs/` → `/`, `home/` → the user's home, `src/lights`, `install/`), and an
offline learning site (`site/` → `rootfs/usr/local/share/learn`). It runs on the owner's PC.
`docs/decisions.md` is what the system is (the source of truth); `docs/lessons.md` holds the
rules learned from corrections; `PROGRESS.md` holds where the work stands.

## Start here (session on the installed PC, from 19 Dec 2026)
1. **First message: remind the owner to discuss updating.** They asked for this reminder.
   Topics are in `docs/pc-checklist.md` § 13. Agree a decision for each before any change.
2. **The owner's bug list.** They installed the release ISO (sha256 5bd7b1d3…2eba0e, commit
   981324f) and found "a few bugs". Ask for the list, fix each one, prove each one on this
   screen.
3. **The checklist.** Walk `docs/pc-checklist.md` with the owner, section by section. Every
   failure becomes a fix with its proof, and a dated line in `docs/lessons.md`.
4. **Remove every checking mechanism from what ships** (owner, 19 Dec 2026: "0 checks
   involved"). Do this last, because `check-lights` helps with checklist § 8. See § 15.
5. **Build the final ISO on this PC** (below). Then follow checklist § 16.
6. **The very end:** the repo keeps only what builds the ISO and the system. This file, the
   progress file, `docs/` and the test tools go (confirm the list with the owner), and history
   is flattened into one commit by a neutral author, with no Co-Authored-By line (checklist § 16).

## Non-negotiables (owner)
- Zero layout, alignment or border defects. Zero warnings, errors or instability. Clean,
  structured, precise and fast code.
- **Nothing in the repo, the ISO or the PC relates to any outside project, person or entity**
  (owner, 19 Dec 2026): no other distribution, desktop or project, none of the owner's other
  work, no personal names, no sources or credits, not even in comments, file names or commit
  messages. Allowed: the programs the system runs, Void itself, and public names that are an
  intentional part of a lesson. It must read as if Void built it. Plain names, checked against
  Void's packages. The scan words come from the owner and are never written in the repo.
- Nothing that checks or tests ships. The name scan is never a script, not even in the repo:
  it is typed by hand. The repo's own test tools (`make check`, `tools/`) stay in the repo.
- Stock apps only, never patched. Small scripts only for the features in `decisions.md`.
- Every setting lives where xbps never overwrites it.

## How to work with the owner
- Plain English. Open every report with one word: DONE, DONE_WITH_CONCERNS, BLOCKED or
  NEEDS_OWNER. Never claim done without proof you just saw (a command's output or a
  screenshot: `grim`, then read the picture). Say what you did not check.
- **A visual or behaviour request is done only when the real screen shows it.** Measure it,
  and see it fail before the fix and pass after. Before reporting, list each thing asked with
  its proof.
- **No silent deviations.** Never change an agreed decision (`decisions.md`) without asking
  first. Check a helper agent's work against `decisions.md` before showing it.
- **Every option offered states what you give up**, not only its strengths. Ask with question
  cards, with the recommended option first.
- Commit subjects say what the product now does, in plain English; the body says why. No
  Co-Authored-By or any other attribution line (owner, 19 Dec 2026). Commit and push to
  `design` after every step that passes its check.
- Ask before spending money, permanently deleting real data, or messaging people. You have a
  standing yes for sudo, installs, push and merge.
- Keep rule files under 150 lines.

## Trying a fix on this PC
- `sh tools/pc-apply.sh` copies `home/` and `rootfs/`, reinstalls the lights program, rebuilds
  the boot menu and reloads Sway. The terminal you run it from survives.
- A change to `home/.local/bin/session`, a service or the kernel options shows after a
  restart. Initramfs changes (`rootfs/etc/dracut.conf.d`): `sudo xbps-reconfigure -f linux6.18`.
- Changes to the site: edit `site/`, run `make site`, then `pc-apply`. The site lives in
  `rootfs/usr/local/share/learn`.
- Package list changes (`install/packages.txt`): also `sudo xbps-install -S <pkg>` here.
- `make check` needs `sudo xbps-install -S ShellCheck` once. It must exit 0 before every
  commit. On Linux it also runs the lights unit tests.
- `sh tools/apptest-guest.sh`, from a terminal in the desktop, starts every app and runs
  every tool once (PASS/FAIL). It is a repo tool: it never ships.

## Building the ISO on this PC (no VM needed: the PC is x86_64 Void)
1. Once: `sudo xbps-install -S squashfs-tools xorriso mtools`. If void-mklive asks for more,
   install what it names. Remove these after the final ISO (checklist § 16).
2. Commit everything first: `iso/build.sh` refuses uncommitted work.
3. `sudo sh iso/build.sh ~/void.iso`. The work folder is `/var/tmp/iso`. It needs the
   network (void-mklive and the packages).
   - If git refuses the repo under sudo ("dubious ownership"), run
     `sudo git config --global --add safe.directory "$PWD"`.
4. A failed build can leave `/proc`, `/sys` and `/dev` mounted under `/var/tmp/iso`. Run
   `findmnt -R /var/tmp/iso` and unmount before removing anything there.
5. `sha256sum ~/void.iso > ~/void.iso.sha256`. Write it to a USB stick with
   `sudo dd if=~/void.iso of=/dev/sdX bs=4M oflag=sync status=progress`, after `lsblk`
   shows which disk is the stick. **Never the PC's own disk.**
- The old Mac tools (`tools/vm-*.sh`, `vmctl.py`, `audit-shots.py`, `build-host-install.sh`)
  drove a QEMU test VM on the Mac. They do not run on this PC.

## Notes carried over
- The two extensions held the site's first page about 30 s on every Firefox start in the
  emulated VM (uBlock holds pages until its lists load). Check the real time (§ 6). If it is
  slow, uBlock's "suspend network activity until lists are loaded" can be turned off by
  policy; the cost is that a few ads may get through in the first second.
- Owner decisions still open: a Caps Lock warning on the lock screen (off now); what the
  site does after day 233 (the count stays at 233/233); adaptive sync (VRR) at 144 Hz (off).
