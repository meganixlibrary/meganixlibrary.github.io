---
title: "XDG Autostart"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/XDG_Autostart"
license: "GFDL-1.3-or-later"
categories: ["Freedesktop.org"]
revision: 858489
updated: "2025-12-22"
---

# XDG Autostart

The [XDG Autostart specification](https://specifications.freedesktop.org/autostart-spec/latest/) defines a method for [autostarting](Autostarting.md) ordinary [desktop entries](Desktop_entries.md) on [desktop environment](Desktop_environment.md) startup and removable medium mounting, by placing them in [specific directories](XDG_Autostart.md#directories).

## Prerequisites

You need to use either a [desktop environment](Desktop_environment.md) that supports it, or a dedicated implementation, like:

- [dex](https://archlinux.org/packages/?name=dex)
- [dapper](https://aur.archlinux.org/packages/dapper/) (AUR)
- [fbautostart](https://aur.archlinux.org/packages/fbautostart/) (AUR)
- [systemd-xdg-autostart-generator](https://systemd.io/DESKTOP_ENVIRONMENTS/#xdg-autostart-integration)

## Directories

The Autostart directories in order of preference are:

- user-specific: `$XDG_CONFIG_HOME/autostart` (`~/.config/autostart` by default)
- system-wide: `$XDG_CONFIG_DIRS/autostart` (`/etc/xdg/autostart` by default) [\[1\]](https://specifications.freedesktop.org/basedir-spec/latest/#referencing)

System-wide desktop entries can be overridden by user-specific entries with the same filename.

> **Tip:**
> - To disable a system-wide entry, create an overriding entry containing `Hidden=true`.
> - To list autostart programs, [install](Help/Reading.md#installation-of-packages) [dex](https://archlinux.org/packages/?name=dex) and run `dex -ad`.

For more details, read [the specification](https://specifications.freedesktop.org/autostart-spec/latest/).
