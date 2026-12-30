---
title: "Framework Laptop 13 (11th Gen Intel Core)"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Framework_Laptop_13_(11th_Gen_Intel_Core)"
license: "GFDL-1.3-or-later"
categories: ["Framework"]
revision: 872875
updated: "2026-05-03"
---

# Framework Laptop 13 (11th Gen Intel Core)

> **This article or section needs expansion.** **Reason:** This page is under construction - read [Framework Laptop 13](Framework_Laptop_13.md) for the time being (Discuss in [Talk:Framework_Laptop_13#Page_per_mainboard](https://wiki.archlinux.org/title/Talk:Framework_Laptop_13#Page_per_mainboard))

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Wi-Fi |  | [See Table](Framework_Laptop_13_(11th_Gen_Intel_Core).md#wi-fibluetooth) |
| Audio | `8086:a0c8` | Yes |
| Touchpad | `093a:0274` | Yes |
| Keyboard |  | Yes |
| Webcam | `0bda:5634` | Yes |
| Fingerprint reader | `27c6:609c` | [Yes](Framework_Laptop_13_(11th_Gen_Intel_Core).md#fingerprint-reader) |
| Bluetooth |  | [See Table](Framework_Laptop_13_(11th_Gen_Intel_Core).md#wi-fibluetooth) |
| TPM |  | Yes |
| Ambient Light Sensor |  | [Yes](Framework_Laptop_13_(11th_Gen_Intel_Core).md#ambient-light-sensor) |

This article covers the installation and configuration of Arch Linux on a Framework Laptop 13 with a 11th Gen Intel Core mainboard.

For a general overview of laptop-related articles and recommendations, see [Laptop](Laptop.md).

## Installation

Ensure you have [linux-firmware](https://archlinux.org/packages/?name=linux-firmware) installed, as pointed out by [Installation guide#Install essential packages](https://wiki.archlinux.org/title/Installation_guide#Install_essential_packages) before reporting hardware issues on the Arch bug tracker or Framework Community boards. It is an optional dependency of [linux](https://archlinux.org/packages/?name=linux) and does not automatically get installed as part of [base](https://archlinux.org/packages/?name=base). Without it, much of the hardware will be detected but may not be fully functional. You will see firmware loading issues in the [journal](Systemd/Journal.md).

## Display

The display module is uncalibrated from factory, giving a suboptimal default sRGB coverage. It is thus recommended to apply [this](https://www.notebookcheck.net/uploads/tx_nbc2/BOE_CQ_______NE135FBM_N41_01.icm) [ICC profile](ICC_profiles.md) if you have this display in order to have better color reproduction.

## Wi-Fi/Bluetooth

| Device Name | PCI ID | Bluetooth USB ID | Working? | Bluetooth? | Notes |
|---|---|---|---|---|---|
| AX200 | `8086:2723` | `8087:0029` | Yes | Yes | Pre-production units |
| AX201 | `8086:a0f0` | `8087:0026` | Yes | Yes | Base/Performance Editions |
| AX201 vPro |  |  | Untested | Untested | Professional Edition |
| AX210 | `8086:2725` | `8087:0032` | Yes | Yes | DIY Edition (Optional) |
| AX210 vPro | `8086:2725` | `8087:0032` | Yes | Yes | DIY Edition (Optional) |

## Speakers

By default, the speakers do not sound very balanced due to the downward firing speakers, so you may want to use an equalizer to fix this. The recommended method is to install [EasyEffects](PipeWire.md#easyeffects) and use the official preset found [here](https://github.com/FrameworkComputer/linux-docs/blob/main/easy-effects/fw13-easy-effects.json).

Alternatively, you can use user-created profiles such as [this one](https://github.com/cab404/framework-dsp) created by cab404.

## Fingerprint reader

Install [fprint](Fprint.md) to enable fingerprint authentication.

If you have fitted a replacement fingerprint reader module you will need to upgrade the firmware following the article on the [Framework knowledgebase](https://knowledgebase.frame.work/en_us/updating-fingerprint-reader-firmware-on-linux-for-13th-gen-and-amd-ryzen-7040-series-laptops-HJrvxv_za) if your reader is not recognised.

## Ambient light sensor

Install [iio-sensor-proxy](https://archlinux.org/packages/?name=iio-sensor-proxy) to enable automatic brightness in Gnome. Other desktop environments are unsupported at this time.

## See also

- [ArchWiki vendor page](Laptop/Framework.md)
- [11th Gen Intel Core Knowlegebase](https://knowledgebase.frame.work/categories/framework-laptop-13-11th-gen-intel-core-BkpcXxYH_) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2025-03-15—HTTP 404\]
- [Framework Linux forum](https://community.frame.work/c/framework-laptop/linux/91)
