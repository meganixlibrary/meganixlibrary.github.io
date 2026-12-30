---
title: "OnexPlayer X1 A"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/OnexPlayer_X1_A"
license: "GFDL-1.3-or-later"
categories: ["OnexPlayer"]
revision: 871308
updated: "2026-04-16"
---

# OnexPlayer X1 A

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU | `1002:1900` | Yes |
| Wi-Fi | `8086:2725` | Yes |
| Bluetooth | `8087:0032` | Yes |
| Audio | `1022:15e3` | Yes |
| Keyboard/Pointer | `258a:001e` | Yes |
| Webcam | `3252:0004` | Yes |
| Fingerprint | `2808:c652` | No |
| Accelerometer |  | wrong device id |

OnexPlayer X1 A is a 10.95" detectable laptop with a 1600x2560 portrait display, touchscreen, and accelerometer for tablet mode.

## Screen orientation

The display panel is physically portrait (1600x2560) and requires rotation for normal laptop use: see [Tablet PC#Screen rotation](Tablet_PC.md#screen-rotation).

## Touchscreen

The touchscreen (NVTK0603) requires calibration to match the display rotation.

## Turbo Button and LED

A Turbo Button and its associated LED are located at the top right corner. The driver for these has been included in the mainline kernel.

- `/sys/devices/platform/oxp-platform/tt_led` controls/indicates the LED state.
- `/sys/devices/platform/oxp-platform/tt_toggle` configures the button behavior:
  - When set to `1`, pressing the button generates a keyboard event (`Super+Ctrl+Alt`).
  - When set to `0`, pressing the button only toggles the LED.
