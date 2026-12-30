---
title: "Samsung ATIV Smart PC Pro XE700T1C"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Samsung_ATIV_Smart_PC_Pro_XE700T1C"
license: "GFDL-1.3-or-later"
categories: ["Samsung", "Tablet PCs"]
revision: 845620
updated: "2025-08-29"
---

# Samsung ATIV Smart PC Pro XE700T1C

> **This article or section is a candidate for merging with [Laptop/Samsung#Model list](Laptop/Samsung.md#model-list).** **Notes:** Only has an ancient and likely now irrelevant advice about the backlight. (Discuss in [Talk:Samsung ATIV Smart PC Pro XE700T1C](https://wiki.archlinux.org/title/Talk:Samsung_ATIV_Smart_PC_Pro_XE700T1C))

> **This article or section is out of date.** **Reason:** This page is ancient (Discuss in [Talk:Laptop#Old laptop pages](https://wiki.archlinux.org/title/Talk:Laptop#Old_laptop_pages))

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Video | `8086:0166` | Yes |
| Front camera | `2232:1036` | No |
| Rear camera | `2232:1034` | Yes |
| Bluetooth | `8087:07da` | Yes |
| Audio | `8086:1e20` | Yes |
| Wi-Fi | `8086:088e` | Yes |
| Touchscreen | `03eb:8411` | Yes |
| Stylus input (Wacom digitiser) | `056a:00ec` | Yes |
| Sensors | `0483:91d1` | Untested |

## Power management

For the backlight brightness to be adjustable, `acpi_backlight=video` must be added. Consult [Backlight#Kernel command-line options](Backlight.md#kernel-command-line-options) for more information.
