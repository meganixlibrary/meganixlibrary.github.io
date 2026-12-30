---
title: "Intel QC71"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Intel_QC71"
license: "GFDL-1.3-or-later"
categories: ["Intel", "TUXEDO", "XMG", "Eluktronics"]
revision: 830986
updated: "2025-04-05"
---

# Intel QC71

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU (Intel) |  | Yes |
| GPU (nvidia) |  | Yes |
| Ethernet |  | Yes |
| Card Reader |  | Yes |
| Wireless |  | Yes |
| Bluetooth |  | Yes |
| Audio |  | Yes |
| Touchpad |  | Yes |
| Webcam |  | Yes |
| Thunderbolt |  | Yes |
| Function Keys |  | Yes |

The Intel QC71 is also known as Intel NUC 9 Extreme Laptop Kit (LAPQC71), XMG FUSION 15 (powered by TUXEDO), Eluktronics Mag-15, Aftershock / LEVEL 51 Vapor 15 Pro, MAINGEAR ELEMENT and Avell A60 Muv.

## Installation

During the installation an external keyboard might be needed.

## Function Keys

Most `Fn` function keys are recognized correctly and given sufficient userspace support they work out of the box. To have working *touchpad toggle* (Fn + F5), and *keyboard brightness up/down* keys (Fn + F6/F7, respectively), you can install [tuxedo-drivers-dkms](https://aur.archlinux.org/packages/tuxedo-drivers-dkms/) (AUR).

Since BIOS version 0114, it is possible to configure Fn+ESC to toggle the Fn lock. This can be configured in the BIOS or with the [qc71-laptop-dkms-git](https://aur.archlinux.org/packages/qc71-laptop-dkms-git/) (AUR) kernel module.

## Lightbar

The LED bar on the front of the device maybe controlled using one of the following:

- the [tuxedo-drivers-dkms](https://aur.archlinux.org/packages/tuxedo-drivers-dkms/) (AUR) kernel driver made by TUXEDO Computers; or
- the [qc71-laptop-dkms-git](https://aur.archlinux.org/packages/qc71-laptop-dkms-git/) (AUR) kernel module.

## Power management

### Battery charge threshold

Since BIOS version 0114, it is possible to configure a percentage threshold at which charging will stop. This can be configured in the BIOS or with the [qc71-laptop-dkms-git](https://aur.archlinux.org/packages/qc71-laptop-dkms-git/) (AUR) kernel module.

### Reduced fan duty cycle and always-on mode

Since BIOS version 0114, it is possible to configure the fans to spin at about 25% of their maximum speed instead of 30% at idle. It is also possible to configure the fans to always be active. These options are configurable in the BIOS or with the [qc71-laptop-dkms-git](https://aur.archlinux.org/packages/qc71-laptop-dkms-git/) (AUR) kernel module.

### TUXEDO Control Center

TUXEDO Computers provides their own Control Center named *TUXEDO Control Center* (short TCC), [tuxedo-control-center-bin](https://aur.archlinux.org/packages/tuxedo-control-center-bin/) (AUR).

TCC helps you to control fan speed, energy and performance.
