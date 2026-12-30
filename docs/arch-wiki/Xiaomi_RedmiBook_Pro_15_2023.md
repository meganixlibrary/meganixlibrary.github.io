---
title: "Xiaomi RedmiBook Pro 15 2023"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Xiaomi_RedmiBook_Pro_15_2023"
license: "GFDL-1.3-or-later"
categories: ["Xiaomi"]
revision: 886145
updated: "2026-09-23"
---

# Xiaomi RedmiBook Pro 15 2023

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU | `1002:15bf` | Yes |
| Wi-Fi | `35f5:7922` | Yes |
| Audio | `1d72:2209` | Yes |
| Touchpad | `04F3:3238` | Yes |
| Webcam | `2b7e:c687` | Yes |
| Fingerprint reader | `10a5:9201` | Needs custom driver |
| Bluetooth | `35f5:7922` | Yes |

This article covers the installation and configuration of Arch Linux on a RedmiBook Pro 15 2023 Ryzen edition laptop. Almost everything seems to work pretty much out the box.

For a general overview of laptop-related articles and recommendations, see [Laptop](Laptop.md).

## Display

[ICC profile](https://drive.google.com/file/d/17KMqWqqmwvNW7srg8Knh2VkDvjCkBmKE/view?usp=sharing) with higher gamma and contrast. The default profile looks much worse.

## Fingerprint reader

Needs [custom driver](https://github-com.translate.goog/vrolife/modern_laptop?_x_tr_sl=auto&_x_tr_tl=en&_x_tr_hl=en-US&_x_tr_pto=wapp) or its [a newer version](https://github.com/vander00/redmibook-fingerprint) to work with [fprintd](Fprint.md).

## S3 sleep / s2idle

S3 sleep is not supported. However, s2idle works out of the box and causes no problems with sleep / hibernation.

If you have trouble with waking up, see [AMDGPU#Failure to suspend to RAM](AMDGPU.md#failure-to-suspend-to-ram).

Trying to enable S3 sleep with ACPI, you may experience white screen, problems with battery and other. It's impossible to set S3 up working.

## Other ACPI issues

There is [error on startup](https://cs4a0d.4pda.ws/30824034/IMG_20240523_101040.jpg) and [amdgpu error is dmesg](https://gitlab.freedesktop.org/drm/amd/-/issues/3027). But seems like theese errors does not touch functionality.

## Speakers

You can use [Lenovo ThinkPad P14s (AMD) Gen 4#Speakers](Lenovo_ThinkPad_P14s_(AMD)_Gen_4.md#speakers) tweak to get better sound.

## Function keys

Additional keys by Xiaomi(Cut, settings, AI) needs [DKMS driver.](https://github-com.translate.goog/vrolife/modern_laptop?_x_tr_sl=auto&_x_tr_tl=en&_x_tr_hl=en-US&_x_tr_pto=wapp)

## Other

[Great optimization guide for this notebook](https://jdecourval.com/ArchLinux/Xiaomi-RedmiBook-Pro-15-2023)
