---
title: "Dell XPS 13 (9305)"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Dell_XPS_13_(9305)"
license: "GFDL-1.3-or-later"
categories: ["Dell"]
revision: 832074
updated: "2025-04-14"
---

# Dell XPS 13 (9305)

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU | Unknown | Yes |
| Wireless (AX200) | Unknown | Yes |
| Bluetooth (AX200) | `8087:0029` | Yes |
| Audio | Unknown | Yes |
| Touchpad |  | Yes |
| Webcam | `0c45:6d13` | Yes |
| Infrared webcam | Unknown | Yes |
| Fingerprint sensor | `27c6:5335` | No |
| Ambient light sensor | Unknown | Yes |

Dell XPS early 2020 edition.

## Installation

In some units, the NVMe drive is configured to operate in RAID mode by default. This may prevent the [boot loader](Arch_boot_process.md#boot-loader) from finding your boot disk. In order to fix this, press `2` to enter the Dell UEFI. Go to *Storage > NVMe Operation* and make sure that *Select AHCI/NVMe* mode is selected.

## Video

Take a look at [XPS 13 (9310) Video drivers (Talk)](https://wiki.archlinux.org/title/Talk:Dell_XPS_13_%289310%29#Video_drivers) if you encounter any screen artifacts in **qt5** programs when using [mesa](https://archlinux.org/packages/?name=mesa) instead of [xf86-video-intel](https://archlinux.org/packages/?name=xf86-video-intel).

## Audio

Unlike the [Dell XPS 13 (9310)](Dell_XPS_13_(9310).md), this laptop's audio appears to work out-of-the-box, or at least using [linux-firmware](https://archlinux.org/packages/?name=linux-firmware).

## Fingerprint sensor

The fingerprint sensor in this device is not supported by the binary driver from the [Dell XPS 13 (9310)](Dell_XPS_13_(9310).md).
