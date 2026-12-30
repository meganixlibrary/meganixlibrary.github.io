---
title: "Razer Book 13 (2020)"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Razer_Book_13_(2020)"
license: "GFDL-1.3-or-later"
categories: ["Razer"]
revision: 831225
updated: "2025-04-05"
---

# Razer Book 13 (2020)

| Device | PCI/USB ID | Working? |
|---|---|---|
| GPU | `8086:9a49` | Yes |
| Wi-Fi | `8086:a0f0` | Yes |
| Speakers | `8086:a0c8` | Yes |
| Microphone | `8086:a0c8` | Yes |
| Touchpad | `1532:026a` | Yes |
| Webcam | `13d3:5447` | Yes |
| Bluetooth | `8087:0026` | Yes |
| Keyboard | `1532:026a` | Yes |
| SD-card reader | `10ec:5260` | Yes |
| Touchscreen | `13d3:5447` | Yes |

The Razer Book 13 (2020) is an ultrabook introduced in late 2020. It features a 13.4" screen (UHD or FullHD), 11th-gen Intel Core processors (i5 or i7) and integrated [Intel Iris Xe graphics](Intel_graphics.md).

## Firmware

Razer is not participating in [fwupd](Fwupd.md). Which means that firmware updates must be done using Windows.

## Audio

This laptop requires [Sound Open Firmware](Advanced_Linux_Sound_Architecture.md#firmware) in order for the soundcard to work.

## Keyboard

Keyboard lighting effects can be controlled using [openrazer-meta-git](https://aur.archlinux.org/packages/openrazer-meta-git/) (AUR). For more information visit [Razer peripherals](Razer_peripherals.md).
