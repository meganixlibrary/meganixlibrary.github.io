---
title: "Roccat"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Roccat"
license: "GFDL-1.3-or-later"
categories: ["Mice", "Keyboards", "Gaming"]
revision: 888901
updated: "2026-10-27"
---

# Roccat

**Roccat** was a manufacturer for gaming mice and keyboards. They function out of the box except for the configurable RGB lighting. Linux was never officially supported by the vendor. However Roccat did support community attempts to create drivers and utilities such as [Roccat Tools](http://roccat.sourceforge.net).

## Installing

The following commands can be used to identify the devices:

`$ lsusb`
```
Bus 003 Device 009: ID 1e7d:2dd2 ROCCAT ROCCAT Kone Pure Ultra
```

To [allow regular users access to the device](Udev.md#allowing-regular-users-to-use-devices) add a rule.

The **roccat-tools** collection consists of sub-packages per device:

- [roccat-tools-arvo](https://aur.archlinux.org/packages/roccat-tools-arvo/) (AUR)
- [roccat-tools-kiro](https://aur.archlinux.org/packages/roccat-tools-kiro/) (AUR)
- [roccat-tools-isku](https://aur.archlinux.org/packages/roccat-tools-isku/) (AUR)
- [roccat-tools-iskufx](https://aur.archlinux.org/packages/roccat-tools-iskufx/) (AUR)
- [roccat-tools-kone](https://aur.archlinux.org/packages/roccat-tools-kone/) (AUR)
- [roccat-tools-koneplus](https://aur.archlinux.org/packages/roccat-tools-koneplus/) (AUR)
- [roccat-tools-konepure](https://aur.archlinux.org/packages/roccat-tools-konepure/) (AUR)
- [roccat-tools-konepuremilitary](https://aur.archlinux.org/packages/roccat-tools-konepuremilitary/) (AUR)
- [roccat-tools-konepureoptical](https://aur.archlinux.org/packages/roccat-tools-konepureoptical/) (AUR)
- [roccat-tools-konextd](https://aur.archlinux.org/packages/roccat-tools-konextd/) (AUR)
- [roccat-tools-konextdoptical](https://aur.archlinux.org/packages/roccat-tools-konextdoptical/) (AUR)
- [roccat-tools-kovaplus](https://aur.archlinux.org/packages/roccat-tools-kovaplus/) (AUR)
- [roccat-tools-kova2016](https://aur.archlinux.org/packages/roccat-tools-kova2016/) (AUR)
- [roccat-tools-lua](https://aur.archlinux.org/packages/roccat-tools-lua/) (AUR)
- [roccat-tools-pyra](https://aur.archlinux.org/packages/roccat-tools-pyra/) (AUR)
- [roccat-tools-ryosmk](https://aur.archlinux.org/packages/roccat-tools-ryosmk/) (AUR)
- [roccat-tools-ryosmkfx](https://aur.archlinux.org/packages/roccat-tools-ryosmkfx/) (AUR)
- [roccat-tools-ryostkl](https://aur.archlinux.org/packages/roccat-tools-ryostkl/) (AUR)
- [roccat-tools-savu](https://aur.archlinux.org/packages/roccat-tools-savu/) (AUR)
- [roccat-tools-skeltr](https://aur.archlinux.org/packages/roccat-tools-skeltr/) (AUR)
- [roccat-tools-sova](https://aur.archlinux.org/packages/roccat-tools-sova/) (AUR)
- [roccat-tools-suora](https://aur.archlinux.org/packages/roccat-tools-suora/) (AUR)
- [roccat-tools-tyon](https://aur.archlinux.org/packages/roccat-tools-tyon/) (AUR)
- [roccat-tools-nyth](https://aur.archlinux.org/packages/roccat-tools-nyth/) (AUR)

A more modern UI is [eruption](https://aur.archlinux.org/packages/eruption/) (AUR) which also supports multiple Roccat devices.
