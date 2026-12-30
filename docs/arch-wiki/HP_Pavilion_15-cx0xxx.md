---
title: "HP Pavilion 15-cx0xxx"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/HP_Pavilion_15-cx0xxx"
license: "GFDL-1.3-or-later"
categories: ["HP"]
revision: 832567
updated: "2025-04-24"
---

# HP Pavilion 15-cx0xxx

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU (Intel) | `8086:3e9b` | Yes |
| GPU (NVIDIA) | `10de:1c8c` | Yes |
| Audio | `8086:a348` | Yes |
| Ethernet | `10ec:8168` | Yes |
| Wi-Fi | `10ec:b822` | Yes |
| Bluetooth | `0bda:b00b` | Yes |
| Touchpad |  | Yes |
| Card reader | `1aea:6625` | Yes |
| Webcam | `04ca:707f` | Yes |

This article covers specific configuration of this laptop.

## Installation

You have to disable Secure Boot. repeatedly press F10 during boot to bring up the BIOS setup, navigate to the boot section and disable Secure Boot.

To prevent the system from booting in Legacy mode, i also recommend to disable CSM/Legacy mode

## Bluetooth

Works out of the box. You may have issues after suspend or a quick reboot. To fix this poweroff the laptop and wait 20 seconds until turning on.

## Card reader

Detected in kernel versions 5.6 and newer. If mounting the card does not work try booting with the kernel parameter `intel_iommu=on` and/or with the kernel parameter `pci=nommconf`.

## Function keys

All media keys work. In order to get the mute LED to work you need to load the `snd_hda_intel` module with the `model=alc295-hp-x360` parameter. This can be done by creating the file:

`/etc/modprobe.d/mute.conf`
```
options snd_hda_intel model=alc295-hp-x360
```

## Hybrid Graphics

Works with [PRIME](PRIME.md) GPU Offloading with nouveau, and Reverse PRIME with the proprietary NVIDIA drivers.

## Hpfall

Not tested, but [hpfall-git](https://aur.archlinux.org/packages/hpfall-git/) (AUR) can be used to detect falls and park the hard drive

## Secure Boot

[Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md), if set properly works with [GRUB](GRUB.md) and [shim](Unified_Extensible_Firmware_Interface/Secure_Boot/implementing-secure-boot.md#shim).

It works, but UEFI is an absolute mess so I would not recommend anyone getting too deep

## Other

The system will not allow changing to boot order when there is BIOS administrator password set.

## See also

- [Hardware probe](https://linux-hardware.org/?probe=39edd5fcd9)
