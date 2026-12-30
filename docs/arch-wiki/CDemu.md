---
title: "CDemu"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/CDemu"
license: "GFDL-1.3-or-later"
categories: ["Optical disc"]
revision: 866433
updated: "2026-02-19"
---

# CDemu

[CDemu](https://cdemu.sourceforge.net/) is a software suite designed to emulate an optical drive and disc (including CD-ROMs and DVD-ROMs). It enables you to use other disk image formats that contain more than just the standard ISO-9660 filesystem, for instance .bin/.cue, .nrg, or .ccd images. `mount` can directly handle only .iso disc images (which contain a single filesystem), but many images contain multiple sessions, mixed data/audio tracks… In short, cdemu enables you to mount nearly any kind of image file with ease.

## Installation

CDemu can be [installed](Help/Reading.md#installation-of-packages) with the package [cdemu-client](https://archlinux.org/packages/?name=cdemu-client). This package pulls [cdemu-daemon](https://archlinux.org/packages/?name=cdemu-daemon) as its dependency, which provides a `cdemu-daemon.service` that will be [started](Help/Reading.md#control-of-systemd-units) by [D-Bus](D-Bus.md) when CDemu is used. Mind this is a [user service](Systemd/User.md). If you are using a custom kernel, instead of the normal `vhba` kernel module package ([vhba-module](https://archlinux.org/packages/?name=vhba-module)) you must use the [DKMS](Dynamic_Kernel_Module_Support.md) variant of the package: [vhba-module-dkms](https://archlinux.org/packages/?name=vhba-module-dkms).

Since systemd does not automatically load drivers for CD/DVD drives, you need to do it manually:

```
# modprobe -a sg sr_mod vhba
```

### GUI

There are several GUIs available:

- GTK/Gnome: [gcdemu](https://aur.archlinux.org/packages/gcdemu/) (AUR) is the official GTK version, which also provides a GNOME panel applet.
- KDE: [kde-cdemu-manager](https://aur.archlinux.org/packages/kde-cdemu-manager/) (AUR) is the KDE equivalent which also integrates with Dolphin's Actions menu when right clicking an image file.

## Examples

Loading a single image to first device:

```
$ cdemu load 0 ~/image.mds
```

Loading multiple-file image to first device:

```
$ cdemu load 0 ~/session1.toc ~/session2.toc ~/session3.toc
```

Loading a text-based image in non-ASCII/non-Unicode encoding:

```
$ cdemu load 0 ~/image.cue --encoding=windows-1250
```

Loading an encrypted image with password provided as an argument:

```
$ cdemu load 0 ~/image.daa --password=seeninplain
```

Unloading first device:

```
$ cdemu unload 0
```

Displaying device status:

```
$ cdemu status
```

Displaying device mapping information:

```
$ cdemu device-mapping
```

Setting daemon debug mask for the first device:

```
$ cdemu daemon-debug-mask 0 0x01
```

Obtaining library debug mask for the first device:

```
$ cdemu library-debug-mask 0
```

Disabling DPM emulation on all devices:

```
$ cdemu dpm-emulation all 0
```

Enabling transfer rate emulation on first device:

```
$ cdemu tr-emulation 0 1
```

Changing device ID of first device:

```
$ cdemu device-id 0 "MyVendor" "MyProduct" "1.0.0" "Test device ID"
```

Enumerating supported parsers:

```
$ cdemu enum-supported-parsers
```

Enumerating supported fragments:

```
$ cdemu enum-supported-fragments
```

Enumerating supported daemon debug masks:

```
$ cdemu enum-daemon-debug-masks
```

Enumerating supported library debug masks:

```
$ cdemu enum-library-debug-masks
```

Displaying daemon and library version:

```
$ cdemu version
```

Enabling support for CSS encryption on drive 0 (For when a DVD video playback is choppy)

```
$ cdemu dvd-report-css 0 1
```
