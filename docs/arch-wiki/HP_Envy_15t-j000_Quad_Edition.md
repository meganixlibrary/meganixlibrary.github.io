---
title: "HP Envy 15t-j000 Quad Edition"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/HP_Envy_15t-j000_Quad_Edition"
license: "GFDL-1.3-or-later"
categories: ["HP"]
revision: 831009
updated: "2025-04-05"
---

# HP Envy 15t-j000 Quad Edition

| Device | PCI/USB ID | Working? |
|---|---|---|
| GPU |  | Yes |
| Ethernet |  | Yes |
| Wireless |  | Yes |
| Audio |  | Yes |
| Touchpad |  | Yes |
| Camera |  | Yes |
| Card Reader |  | Yes |
| Fingerprint Reader |  | No |

The HP Envy 15t-j000 Quad Edition is a laptop released in 2013.

## Installation

This laptop has secure boot enabled by default. In order to install Arch this should be disabled. UEFI should be set to legacy mode.

## Battery and Power Management

The rated battery life for this laptop is 9hrs and with configuration [5.5 hrs is usually possible](https://web.archive.org/web/20210422044632/https://answers.yahoo.com/question/index?qid=20130630193950AAXQF6h).

[Install](Help/Reading.md#installation-of-packages) [acpi](https://archlinux.org/packages/?name=acpi), [thermald](https://archlinux.org/packages/?name=thermald), [tlp](https://archlinux.org/packages/?name=tlp), [iw](https://archlinux.org/packages/?name=iw), [smartmontools](https://archlinux.org/packages/?name=smartmontools), [intel-ucode](https://archlinux.org/packages/?name=intel-ucode) and [cpupower](https://archlinux.org/packages/?name=cpupower).

[Start/enable](Help/Reading.md#control-of-systemd-units) `thermald.service` and `cpupower.service`

See [TLP](TLP.md) for details on its configuration and the page dedicated to the [microcode](Microcode.md) for explanation on loading it.

## Trackpad

The trackpad for this laptop supports a virtual scroll wheel. To enable it, comment out the following:

`/etc/X11/xorg.conf.d/10-evdev.conf`
```
Section "InputClass"
       Identifier "evdev touchpad catchall"
       MatchIsTouchpad "on"
       MatchDevicePath "/dev/input/event*"
       Driver "evdev"
EndSection
```

## GPU

If you have the version of this laptop with an NVIDIA card, see [NVIDIA Optimus](NVIDIA_Optimus.md).

## Fingerprint Reader

This laptop comes with a fingerprint reader but there is no Linux driver for it.

## mSATA SSD

This laptop has a mSATA bay that can be used as a cache for a hard drive. See [Bcache](Bcache.md) or [LVM#Cache](LVM.md#cache) for details.
