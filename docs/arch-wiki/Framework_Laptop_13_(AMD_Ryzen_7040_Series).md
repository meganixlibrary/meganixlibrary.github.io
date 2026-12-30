---
title: "Framework Laptop 13 (AMD Ryzen 7040 Series)"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Framework_Laptop_13_(AMD_Ryzen_7040_Series)"
license: "GFDL-1.3-or-later"
categories: ["Framework"]
revision: 873335
updated: "2026-05-08"
---

# Framework Laptop 13 (AMD Ryzen 7040 Series)

> **This article or section needs expansion.** **Reason:** This page is under construction - read [Framework Laptop 13](Framework_Laptop_13.md) for the time being (Discuss in [Talk:Framework_Laptop_13#Page_per_mainboard](https://wiki.archlinux.org/title/Talk:Framework_Laptop_13#Page_per_mainboard))

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU |  | Yes |
| Wi-Fi | `14c3:0616` | [Yes](Framework_Laptop_13_(AMD_Ryzen_7040_Series).md#wi-fi) |
| Audio | `1002:1640` | Yes |
| Touchpad | `093a:0274` | Yes |
| Keyboard |  | [Yes](Framework_Laptop_13_(AMD_Ryzen_7040_Series).md#keyboard) |
| Webcam (1st Gen) | `0bda:5634` | Yes |
| Webcam (2nd Gen) | `32ac:001c` | Yes |
| Fingerprint reader | `27c6:609c` | [Yes](Framework_Laptop_13_(AMD_Ryzen_7040_Series).md#fingerprint-reader) |
| Bluetooth | `0e8d:e616` | Yes |
| TPM |  | Yes |
| Ambient light sensor |  | [Yes](Framework_Laptop_13_(AMD_Ryzen_7040_Series).md#ambient-light-sensor) |

This article covers the installation and configuration of Arch Linux on a Framework Laptop 13 with a AMD Ryzen 7040 Series mainboard.

For a general overview of laptop-related articles and recommendations, see [Laptop](Laptop.md).

## Installation

Ensure you have [linux-firmware](https://archlinux.org/packages/?name=linux-firmware) installed, as pointed out by [Installation guide#Install essential packages](https://wiki.archlinux.org/title/Installation_guide#Install_essential_packages) before reporting hardware issues on the Arch bug tracker or Framework Community boards. It is an optional dependency of [linux](https://archlinux.org/packages/?name=linux) and does not automatically get installed as part of [base](https://archlinux.org/packages/?name=base). Without it, much of the hardware will be detected but may not be fully functional. You will see firmware loading issues in the [journal](Systemd/Journal.md).

## Display

The Ryzen 7040 Series can be configured with one of two different displays.

The default 2256x1504 resolution display has 400nit brightness and 60Hz refresh rate. The matte display module is manufactured by [BOE](https://en.wikipedia.org/wiki/BOE_Technology) and is uncalibrated from factory, giving a suboptimal default sRGB coverage. It is thus recommended to apply [this](https://www.notebookcheck.net/uploads/tx_nbc2/BOE_CQ_______NE135FBM_N41_03.icm) [ICC profile](ICC_profiles.md) if you have this display in order to have better color reproduction.

The newer 2880x1920 resolution display, better known as the 2.8k display module has 30-120Hz [variable refresh rate](Variable_refresh_rate.md) and [10-bit color](AMDGPU.md#10-bit-color) support. This display can be identified by the rounded top corners. The 2.8k display resolution at 256 DPI is perfect for 2x scaling factor as many desktop environments under Linux currently struggle with fractional scaling. [This](https://www.notebookcheck.net/uploads/tx_nbc2/BOE0CB4_01.icm) [ICC profile](ICC_profiles.md) is available to improve color reproduction.

## Speakers

By default, the speakers do not sound very balanced due to the downward firing speakers, so you may want to use an equalizer to fix this. The recommended method is to install [EasyEffects](PipeWire.md#easyeffects) and use the official preset found [here](https://github.com/FrameworkComputer/linux-docs/blob/main/easy-effects/fw13-easy-effects.json).

Alternatively, you can use user-created profiles such as [this one](https://github.com/cab404/framework-dsp) created by cab404.

## Power management

[power-profiles-daemon](https://archlinux.org/packages/?name=power-profiles-daemon) should be installed and [enabled](Help/Reading.md#control-of-systemd-units) to be able to control power states. AMD and Framework do not recommend the use of [tlp](https://archlinux.org/packages/?name=tlp) - see [\[1\]](https://knowledgebase.frame.work/en_us/optimizing-ubuntu-battery-life-Sye_48Lg3) [\[2\]](https://community.frame.work/t/tracking-ppd-v-tlp-for-amd-ryzen-7040/39423/9).

## Wi-Fi

You will be limited to 802.11n (Wi-Fi 4) and 2.4GHz bands if you do not configure the [regulatory domain](Network_configuration/Wireless/tips-and-tricks.md#respecting-the-regulatory-domain).

There have been reports of Wi-Fi stability and throughput improvements when using [iwd](Iwd.md), either directly or as the [NetworkManager backend](NetworkManager/tips-and-tricks.md#using-iwd-as-the-wi-fi-backend).

## Fingerprint reader

Install [fprint](Fprint.md) to enable fingerprint authentication. You will need to upgrade the fingerprint reader firmware following the article on the [Framework knowledgebase](https://knowledgebase.frame.work/en_us/updating-fingerprint-reader-firmware-on-linux-for-13th-gen-and-amd-ryzen-7040-series-laptops-HJrvxv_za) if your reader isn't recognised.

## Ambient light sensor

Install [iio-sensor-proxy](https://archlinux.org/packages/?name=iio-sensor-proxy) to enable automatic brightness in Gnome and KDE. Other desktop environments are unsupported at this time.

## Firmware

[fwupd](Fwupd.md) is support is offered by Framework. It is highly recommended to upgrade to BIOS 3.05 for maximum compatibility. Full instructions, changelogs, known issues and EFI shell updaters can be found in the [Framework knowlegebase](https://knowledgebase.frame.work/en_us/framework-laptop-13-bios-and-driver-releases-amd-ryzen-7040-series-r1rXGVL16#lvfs).

Custom [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md) keys can be installed.

## Keyboard

The keyboard uses a custom connector which means that the keyboard does not have a PCI/USB ID. The keyboard is handled by the i8042 kernel module.

## Troubleshooting

### Wakeup issues

Some users experience issues on wakeup from suspend / hibernate, as the framework has a chance of rebooting instead of waking up. The wifi module Mediatek MT7921 seems to cause this. As a workaround, turn off wifi before suspend and enable it after wakeup. The following systemd service automates this for both wifi and bluetooth for suspend / hibernate / suspend-then-hibernate: (See [\[3\]](https://www.freedesktop.org/software/systemd/man/latest/systemd.special.html#sleep.target))

`/etc/systemd/system/rfkill-before-sleep.service`
```
[Unit]
Description=Disable wifi and bluetooth before suspend
DefaultDependencies=no
StopWhenUnneeded=yes
Before=sleep.target

[Service]
Type=oneshot
RemainAfterExit=yes
ExecStart=/usr/sbin/rfkill block all
ExecStop=/usr/sbin/rfkill unblock all

[Install]
WantedBy=sleep.target
```

Additionally, the computer can sometimes fail to wake up if a display adapter is plugged into the port on the left side, closest to the user. [\[4\]](https://community.frame.work/t/framework-13-amd-return-from-sleep-causes-reboot/64743/7) Display out is not supported on this port per the 7040 series' [card functionality diagram](https://knowledgebase.frame.work/expansion-card-functionality-on-framework-laptop-13-amd-ryzen-7040-series-SkrVx7gAh).

### Video freezes

Some users experience video freezes. System became completely unresponsive and cames back after a few minutes.

The following [kernel parameter](Kernel_parameters.md) seems to fix this issue :

`amdgpu.dcdebugmask=0x10`

[see 1](https://gitlab.freedesktop.org/drm/amd/-/issues/3647)

[see 2](https://community.frame.work/t/amdgpu-error-queueing-dmub-command-status-2-when-waking-from-suspend/53155?page=3)

## See also

- [ArchWiki vendor page](Laptop/Framework.md)
- [AMD Ryzen 7040 Series Knowledge base](https://knowledgebase.frame.work/categories/framework-laptop-13-amd-ryzen-7040-series-Bk0rYzMcJx)
- [Framework Linux forum](https://community.frame.work/c/framework-laptop/linux/91)
