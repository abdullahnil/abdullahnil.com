---
baslik: fedora-post-install
ozet: A setup tool that gets a fresh Fedora Workstation ready with one script; it detects the hardware and holds back updates that could freeze the desktop until the next reboot.
sonuc: From a clean install to the system I use, in two reboots
tur: Command-line tool · Open source
etiketler: Bash, Fedora, DNF5, Btrfs, NVIDIA, GNOME
rol: The steps came from my own installs: I decided which settings, apps and safeguards were needed and tested the script on my own computer. Most of the code was written together with Claude.
---
## Problem

Every time I reinstalled Fedora I did the same things by hand: RPM Fusion, the NVIDIA driver, codecs, Btrfs
snapshots, GNOME settings, the dual-boot clock with Windows, gaming tools. On top of that, updating mesa or
gnome-shell while GNOME was running could freeze the desktop.

## What it does

- Detects the hardware (NVIDIA card, Btrfs, battery, Windows partition) and runs only the steps that fit that computer.
- Holds back updates that touch packages which could freeze the desktop and applies them on the next reboot
  (`dnf --offline`) instead of live.
- Takes a Btrfs snapshot before and after every DNF transaction. The commonly recommended plugin doesn't work with
  DNF5, so it sets this up with DNF5's own plugin.
- Safe to run again: finished steps are skipped. `--dry-run` shows what it would do without changing anything.
- Offers checklists for apps, gaming tools, GNOME extensions and preferences; it sums up the choices and asks once
  more before going ahead.
