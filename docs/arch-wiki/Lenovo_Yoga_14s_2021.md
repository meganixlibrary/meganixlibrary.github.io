---
title: "Lenovo Yoga 14s 2021"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_Yoga_14s_2021"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 831191
updated: "2025-04-05"
---

# Lenovo Yoga 14s 2021

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad |  | Yes |
| Keyboard |  | Yes |
| GPU |  | Yes |
| [Wi-Fi](Lenovo_Yoga_14s_2021.md#wi-fi) |  | Yes |
| Bluetooth |  | Yes |
| [Screen](Lenovo_Yoga_14s_2021.md#screen) |  | Yes |
| [Audio](Lenovo_Yoga_14s_2021.md#audio) |  | Yes |
| Webcam (optical) |  | Yes |
| [Webcam (infrared)](Lenovo_Yoga_14s_2021.md#webcam-infrared) |  | Yes |
| Ambient light sensor |  | Yes |

This page is for the Lenovo Yoga 14s 2021 (ITL / IHU) laptop with Intel Core i5-1135G7 / i5-11300H processor, delivered starting from 2020-11-01 (China). It may be branded with different model names in other regions.

Most things will work out-of-the-box, if you just follow the normal set-up method. However, there are some issues you may want to solve before or during installation.

## Installation

If your Wi-Fi interface is missing, simply power-off and re-boot your device.

## Screen

Users may experience far more laggy animations in Plasma Wayland sessions than in X11 ones. This situation is known to be greatly relieved if this extra kernel parameter is added:

```
i915.enable_guc=3
```

This workaround is only tested on an i5-11300H processor. One should test if it works on i5-1135G7 too.

## Wi-Fi

The Wi-Fi interface is missing sometimes after rebooting from Windows, but `rfkill` can still discover it.

It is known that after powering-off and booting again, this will be corrected.

## Audio

This laptop requires [Sound Open Firmware](Advanced_Linux_Sound_Architecture.md#firmware) in order for the soundcard to work.

## Webcam (Infrared)

This laptop comes with infrared camera and light, to support Windows Hello. The infrared webcam can be detected on Linux automatically, but the light does not work by default.

To make them work, install and configure [linux-enable-ir-emitter](https://aur.archlinux.org/packages/linux-enable-ir-emitter/) (AUR).

See more instruction on [Howdy](Howdy.md), a program that imitates Windows Hello on Linux.
