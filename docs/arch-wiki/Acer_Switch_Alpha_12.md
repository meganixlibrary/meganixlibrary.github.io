---
title: "Acer Switch Alpha 12"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Acer_Switch_Alpha_12"
license: "GFDL-1.3-or-later"
categories: ["Acer"]
revision: 830887
updated: "2025-04-05"
---

# Acer Switch Alpha 12

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU |  | Yes |
| Touchscreen |  | Yes |
| Wireless |  | Yes |
| Audio |  | Yes |
| Touchpad |  | Yes |
| Camera |  | Partial |
| Bluetooth |  | Yes |
| MicroSD Reader |  | Yes |
| Accelerometer |  | Untested |
| Luxsensor |  | Yes |
| Gyroscope |  | Yes |

The [Acer Switch Alpha 12](https://www.acer.com/ac/en/US/content/acerdesign-switchalpha12) is a two 2 in 1 [Tablet PC](Tablet_PC.md) device, equipped with a 12 inch 2160 x 1440 display. This page was written using the SA5-271-38U0 version with an i3-6100 CPU and 4GB of RAM.

## Installation

Disable [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md), which requires you to set a Supervisor Password. Optionally, enable the "F12 Boot Menu". To go into the UEFI, press "Volume Up" while powering up the device.

The remaining part of the installation should be the same as on every other x86 System.

## Camera

Camera on the back is not detected as of May 2018.

## Power Management

[tlp](https://archlinux.org/packages/?name=tlp) is working fine. You may want to exclude the detachable keyboard from USB auto-suspend, otherwise it misbehaves.

## Sensors

Luxsensor and Gyroscope are working well with [iio-sensor-proxy](https://archlinux.org/packages/?name=iio-sensor-proxy) installed.
