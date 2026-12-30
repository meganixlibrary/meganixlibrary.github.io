---
title: "HP Envy x360 15-ew0xxx"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/HP_Envy_x360_15-ew0xxx"
license: "GFDL-1.3-or-later"
categories: ["HP"]
revision: 884140
updated: "2026-08-31"
---

# HP Envy x360 15-ew0xxx

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad |  | Yes |
| Keyboard |  | Yes |
| GPU (Intel) | `8086:46a8` | Yes |
| GPU (NVIDIA) |  | Yes |
| Webcam | `04f2:b767` | Yes |
| IR Webcam | `1234:abcd` | Yes |
| Bluetooth |  | Yes |
| SD-card reader |  | Yes |
| Speakers |  | Yes |
| Microphone |  | Yes |
| Audio Toggle LEDs |  | No |
| Wi-Fi | `8086:51f0` | Yes |
| TPM |  | Yes |
| Screen orientation sensor |  | Untested |
| Touch screen |  | Yes |
| Stylus |  | Yes |

## Installation

This laptop comes with [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md) enabled, so this must be disabled for the Arch Linux ISO to boot.

## Firmware

### Hibernation

After resuming from hibernation, excluding the power and camera toggle button, the keyboard and mouse *might* not work. However, all connected USB devices and the touch screen still work.

### Secure Boot

This device allows the use of custom keys, but it is untested whether Microsoft Windows keys are required to make the dedicated graphics work. The card works with the Windows keys.

## See also

- Using the IR Camera to imitate Windows Hello: [Howdy](Howdy.md)
