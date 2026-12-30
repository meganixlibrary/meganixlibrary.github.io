---
title: "Samsung ATIV Book 9 Lite NP905S3G-K02"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Samsung_ATIV_Book_9_Lite_NP905S3G-K02"
license: "GFDL-1.3-or-later"
categories: ["Samsung"]
revision: 868389
updated: "2026-03-08"
---

# Samsung ATIV Book 9 Lite NP905S3G-K02

> **This article or section is a candidate for merging with [Laptop/Samsung](Laptop/Samsung.md).** **Notes:** Nothing here that can't be summed in the table. (Discuss in [Talk:Samsung ATIV Book 9 Lite NP905S3G-K02](https://wiki.archlinux.org/title/Talk:Samsung_ATIV_Book_9_Lite_NP905S3G-K02))

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad |  | Yes |
| Keyboard |  | Yes |
| GPU | `1002:983d` | Yes |
| Webcam | `2232:1054` | Untested |
| Ethernet | `10ec:8168` | Yes |
| Bluetooth | `0cf3:3004` | Untested |
| Audio | `1002:9840` | Untested |
| Wi-Fi | `168c:0036` | Untested |

## Installation

Set the firmware to EFI OS and deactivate [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md). If GRUB UEFI will not be loaded after installation and configuration, then the GRUB EFI executable might not at the right location. In this case, the GRUB EFI executable can be moved to the right location on the EFI system partition as described in [GRUB#Default/fallback boot path](GRUB/troubleshooting.md#defaultfallback-boot-path).
