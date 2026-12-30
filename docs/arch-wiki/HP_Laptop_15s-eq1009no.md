---
title: "HP Laptop 15s-eq1009no"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/HP_Laptop_15s-eq1009no"
license: "GFDL-1.3-or-later"
categories: ["HP"]
revision: 842590
updated: "2025-08-03"
---

# HP Laptop 15s-eq1009no

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Bluetooth |  | Yes |
| Webcam |  | Yes |
| Wi-Fi | `10ec:c821` | Yes |
| GPU (AMD) | `1002:15d8` | Yes |
| Touchpad |  | Yes |
| Keyboard |  | Yes |
| TPM |  | Untested |
| SD-card reader |  | Yes |
| Audio (Onboard + jack) | `1022:15e3` | Yes |
| Audio (HDMI?) | `1002:15de` | Untested |
| Speakers |  | Yes |
| Microphone |  | Yes |

## Introduction

The HP 15s-eq1009no is a laptop featuring a 15.6" FHD SVA display, 8GB of RAM (2x4GB, 2400MHz), 256GB NVMe SSD and a AMD Athlon Silver 3050U with integrated graphics.

## Installation

The Realtek RTL8821CE network card and integrated AMD GPU graphics card require [linux-firmware](https://archlinux.org/packages/?name=linux-firmware) to be installed.

## Accessibility

The UEFI setup is a simple, text-based interface, navigated with a keyboard. It does not expose many options apart from the standard time/date settings, and boot configuration. To show a list of all available menus, press `Esc`. To access the UEFI setup, press `F10`. To access the boot menu, press `F9`.
