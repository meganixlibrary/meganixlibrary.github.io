---
title: "Back In Time"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Back_In_Time"
license: "GFDL-1.3-or-later"
categories: ["Backup"]
revision: 881951
updated: "2026-07-20"
---

# Back In Time

From [upstream](https://github.com/bit-team/backintime?tab=readme-ov-file#back-in-time):

Back In Time is a comfortable and well-configurable graphical frontend (*backintime-qt*) for incremental backups using [rsync](Rsync.md), with a command-line version also available (*backintime*). Modified files are transferred, while unchanged files are linked to the new directory using rsync's hard link feature, saving storage space. Restoring is straightforward via file manager, command line or Back In Time itself.

## Installation

[Install](Help/Reading.md#installation-of-packages) [backintime](https://aur.archlinux.org/packages/backintime/) (AUR) for the GUI version or [backintime-cli](https://aur.archlinux.org/packages/backintime-cli/) (AUR) for a CLI-only version.

## Usage

For the graphical interface (GUI) run *backintime-qt*. For the command line interface (CLI), run *backintime*.

For the GUI version two starters are installed in your desktop environment: *Back In Time* and *Back In Time (root)*. The latter will [start the GUI with root privileges](Privilege_elevation_for_graphical_applications.md) (using [pkexec(1)](https://man.archlinux.org/man/pkexec.1)) and can be used to backup files other than the current user's own files in `/home`.

## Enable scheduling

The scheduling of backup jobs is realized using [cron](Cron.md).

By default, no service are [automatically enabled](Systemd.md#enable-installed-units-by-default): you will need to [enable](Help/Reading.md#control-of-systemd-units) the [cron service](Cron.md#activation-and-autostart) relevant to the cron provider you have installed.

*Back In Time* will warn you, if `cron` is not available [\[1\]](https://github.com/bit-team/backintime/commit/6d77e319cd9c15f54dd60acc7879b938535d317c).

## See also

- [Upstream project](https://github.com/bit-team/backintime) at Microsoft GitHub
- [Known Problems and Workarounds](https://github.com/bit-team/backintime?tab=readme-ov-file#known-problems-and-workarounds) (README.md)
- [FAQ](https://github.com/bit-team/backintime/blob/dev/FAQ.md)
  - [Errors & Solutions](https://github.com/bit-team/backintime/blob/dev/FAQ.md#problems-errors--solutions)
- [Mailing list *bit-dev*](https://mail.python.org/mailman3/lists/bit-dev.python.org/)
- [User manual](https://backintime.readthedocs.io/en/latest/)
