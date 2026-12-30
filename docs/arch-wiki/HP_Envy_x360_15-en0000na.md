---
title: "HP Envy x360 15-en0000na"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/HP_Envy_x360_15-en0000na"
license: "GFDL-1.3-or-later"
categories: ["HP"]
revision: 845590
updated: "2025-08-29"
---

# HP Envy x360 15-en0000na

The HP Envy X360 15-en0000na was released in 2020. It has a Ryzen Mobile 7 4700U with Radeon (Renoir) Graphics and 16GB of DDR4 RAM.

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Bluetooth | `10ec:c822` | Yes |
| Webcam |  | Yes |
| Wi-Fi | `10ec:c822` | Yes |
| Fingerprint reader |  | Untested |
| GPU | `1002:1636` | Yes |
| Audio | `1002:1637` | Yes |
| SD-card reader | `10ec:522a` | Yes |

## Installation

This laptop has [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md) enabled by default, with Windows 10 pre-installed.

See [Dual boot with Windows](Dual_boot_with_Windows.md) for the common steps to ensure a good coexistence.

The NVMe drive is `/dev/nvme0n1`.

## Power management

See [Power management/Suspend and hibernate#Changing suspend method](Power_management/Suspend_and_hibernate.md#changing-suspend-method), the only working state is `s2idle`.

## Firmware

[fwupd](Fwupd.md) does not support this device yet.

## Tablet mode

This Laptop has a sensor built in to detect if it is in tablet mode. This has not yet been tested.

## Fingerprint sensor

The Fingerprint Sensor can not be detected. It doesn't appear in the output of `lsusb` and libfprint doesn't work on this device.
