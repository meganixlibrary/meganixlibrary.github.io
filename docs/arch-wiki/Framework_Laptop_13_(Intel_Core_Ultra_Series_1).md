---
title: "Framework Laptop 13 (Intel Core Ultra Series 1)"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Framework_Laptop_13_(Intel_Core_Ultra_Series_1)"
license: "GFDL-1.3-or-later"
categories: ["Framework"]
revision: 865044
updated: "2026-02-11"
---

# Framework Laptop 13 (Intel Core Ultra Series 1)

> **This article or section needs expansion.** **Reason:** This page is under construction - read [Framework Laptop 13](Framework_Laptop_13.md) for the time being (Discuss in [Talk:Framework_Laptop_13#Page_per_mainboard](https://wiki.archlinux.org/title/Talk:Framework_Laptop_13#Page_per_mainboard))

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU |  | Yes |
| Wi-Fi | `8086:2725` | Yes |
| Audio | Unknown | Yes |
| Touchpad | Unknown | Yes |
| Keyboard | Unknown | Yes |
| Webcam | `32ac:001c` | Yes |
| Fingerprint reader | `27c6:609c` | Yes |
| Bluetooth | `8087:003` | Yes |
| TPM |  | Untested |
| Ambient light sensor |  | Untested |

This article covers the installation and configuration of Arch Linux on a Framework Laptop 13 with an Intel Core Ultra Series 1 mainboard.

For a general overview of laptop-related articles and recommendations, see [Laptop](Laptop.md).

## Display

The Core Ultra Series 1 can be configured with one of two different displays.

The default 2256x1504 resolution display has 400nit brightness and 60Hz refresh rate. The matte display module is manufactured by [BOE](https://en.wikipedia.org/wiki/BOE_Technology) and is uncalibrated from factory, giving a suboptimal default sRGB coverage. It is thus recommended to apply [this](https://www.notebookcheck.net/uploads/tx_nbc2/BOE_CQ_______NE135FBM_N41_03.icm) [ICC profile](ICC_profiles.md) if you have this display in order to have better color reproduction.

The newer 2880x1920 resolution display, better known as the 2.8k display module has 30-120Hz [variable refresh rate](Variable_refresh_rate.md) and [10-bit color](https://wiki.archlinux.org/title/HDR_monitor_support) support. This display can be identified by the rounded top corners. The 2.8k display resolution at 256 DPI is perfect for 2x scaling factor as many desktop environments under Linux currently struggle with fractional scaling. [This](https://www.notebookcheck.net/uploads/tx_nbc2/BOE0CB4.icm) [ICC profile](ICC_profiles.md) is available to improve color reproduction.

## Speakers

By default, the speakers do not sound very balanced due to the downward firing speakers, so you may want to use an equalizer to fix this. The recommended method is to install [EasyEffects](PipeWire.md#easyeffects) and use the official preset found [here](https://github.com/FrameworkComputer/linux-docs/blob/main/easy-effects/fw13-easy-effects.json).

Alternatively, you can use user-created profiles such as [this one](https://github.com/cab404/framework-dsp) created by cab404.

## Fingerprint reader

Install [fprint](Fprint.md) to enable fingerprint authentication.

## Ambient light sensor

Install [iio-sensor-proxy](https://archlinux.org/packages/?name=iio-sensor-proxy) to enable automatic brightness in Gnome.

## See also

- [ArchWiki vendor page](Laptop/Framework.md)
- [Intel Core Ultra Series 1 Knowlegebase](https://knowledgebase.frame.work/categories/framework-laptop-13-intel-core-ultra-series-1-Hkng_fzcyl)
- [Framework Linux forum](https://community.frame.work/c/framework-laptop/linux/91)
