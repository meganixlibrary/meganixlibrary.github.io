---
title: "Acer Predator PT515-52"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Acer_Predator_PT515-52"
license: "GFDL-1.3-or-later"
categories: ["Acer"]
revision: 886453
updated: "2026-09-28"
---

# Acer Predator PT515-52

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad | `04F3:3127` | Yes |
| Keyboard | `0d62:7cb0` | Yes |
| GPU | `10de:1ed1` | Yes |
| Webcam | `04f2:b5c5` | Yes |
| Ethernet | `10ec:3000` | Untested |
| Bluetooth | `8087:0026` | Yes |
| Audio |  | Yes |
| Wi-Fi | `8086:06f0` | Yes |
| TPM |  | Untested |

## Installation

"Optane with RAID" mode is enabled by default. AHCI mode **must** be used, otherwise the system will not boot.

Changing the storage mode from "Optane with RAID" to AHCI may be challenging as the BIOS does not list the option to do so by default. Going to the main tab in the UEFI menu, and pressing `Ctrl+s` brings up the relevant option.

## Accessibility

The appearance of the BIOS is simple and colorful, so it may not work well with OCR software. It does not requires the user to use a mouse.

> **Note:** Blind users should request the help of a sighted person to change BIOS settings
