---
title: "homectl(1): Mounting User Record Properties"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/homectl.html#Mounting%20User%20Record%20Properties"
license: "LGPL-2.1-or-later"
summary: "Create, remove, change or inspect home directories"
part_of: "homectl.1.md"
---

# homectl(1): Mounting User Record Properties

## `--nosuid=BOOL`, `--nodev=BOOL`, `--noexec=BOOL`

Configures the `nosuid`, `nodev` and `noexec` mount options for the home directories. By default, `nodev` and `nosuid` are on, while `noexec` is off. For details about these mount options see [mount(8)](https://man7.org/linux/man-pages/man8/mount.8.html).

Added in version 245.
