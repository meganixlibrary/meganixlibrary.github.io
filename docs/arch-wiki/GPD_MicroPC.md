---
title: "GPD MicroPC"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/GPD_MicroPC"
license: "GFDL-1.3-or-later"
categories: ["GPD"]
revision: 870402
updated: "2026-04-02"
---

# GPD MicroPC

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU | `8086:3185` | Yes |
| Audio | `8086:3198` | Yes |
| Ethernet | `10ec:8168` | Yes |
| Wi-Fi | `8086:3165` | Yes |
| Bluetooth | `8087:0a2a` | Yes |
| SD Card Reader | `0bda:0316` | Yes |

This page applies to the [GPD MicroPC](https://www.gpd.hk/gpdmicropc).

## Installation

[Install](Help/Reading.md#installation-of-packages) the [linux-firmware-qlogic](https://archlinux.org/packages/?name=linux-firmware-qlogic) package to fix most external display issues. UHD external displays on both DP and HDMI are supported at 60hz and above, lower refresh rates may cause a flashing or blank screen.

## Configuration

### Kernel modules

For an working keyboard during boot, add battery to the preloaded modules:

`/etc/mkinitcpio.conf`
```
...
MODULES=(battery)
...
```

### Screen rotation

For the correct screen rotation see [Tablet PC#Screen rotation](Tablet_PC.md#screen-rotation).

## Charge control

Charge control is not possible directly. Only with some hardware hack *manual* charge control can be added; see [this reddit post](https://reddit.com/r/gpdmicropc/comments/tdg7o6) for more information.

## MongoDB Service will Coredump

See [MongoDB#Some computer just cannot run MongoDB](MongoDB.md#some-computer-just-cannot-run-mongodb).
