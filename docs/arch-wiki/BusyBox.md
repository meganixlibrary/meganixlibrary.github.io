---
title: "BusyBox"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/BusyBox"
license: "GFDL-1.3-or-later"
categories: ["Init"]
revision: 806757
updated: "2024-04-24"
---

# BusyBox

**Related articles**

- [mkinitcpio](Mkinitcpio.md)
- [init](Init.md)

[BusyBox](https://en.wikipedia.org/wiki/BusyBox) provides many common UNIX utilities in a single small executable for embedded systems. The package includes runit; see [runit](Runit.md) for more information.

> **Note:** Do not expect full drop-in replacement and compatibility. Certain utilities may not exist, and for those that do, there may be missing options.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [busybox](https://archlinux.org/packages/?name=busybox) package.

Busybox commands are symbolic links to `/usr/bin/busybox` and thus take very little space. This is especially interesting for low-footprint systems.

## Usage

### getty

The gettys are defined in the file `/etc/inittab`. By default, getty is started on ttys 1 through 4.

In order to enable/disable gettys:

`/etc/inittab`
```
tty2::respawn:/sbin/agetty -8 -s 38400 tty2 linux
```

Just replace `tty2` with the tty you want getty to start on. If you want init to ask you before starting getty, then replace `respawn` with `askfirst`.

### mdev

See [Gentoo:mdev](https://wiki.gentoo.org/wiki/mdev).

### runit

See [runit](Runit.md).

## See also

- [Wikipedia:ToyBox](https://en.wikipedia.org/wiki/ToyBox)
