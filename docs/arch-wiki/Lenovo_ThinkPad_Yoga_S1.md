---
title: "Lenovo ThinkPad Yoga S1"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_ThinkPad_Yoga_S1"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 883304
updated: "2026-08-14"
---

# Lenovo ThinkPad Yoga S1

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad |  | Yes |
| Touchscreen |  | Yes |
| Keyboard |  | Yes |
| Video |  | Yes |
| Webcam |  | Untested |
| Bluetooth |  | Untested |
| Audio |  | Yes |
| Wireless |  | Yes |
| Sensors |  | Yes |

## Installation

All you need is to disable [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md) and install Arch Linux as usual, Legacy install is also possible

## Video

The screen is very PWMed, so you might need to [fix](Backlight.md#backlight-pwm-modulation-frequency-intel-i915-only) it. Also [TearFree video](Intel_graphics.md#tearing) works great

## Sensors

[thinkpad-yoga-scripts-git](https://aur.archlinux.org/packages/thinkpad-yoga-scripts-git/) (AUR) provides service for ambient light sensor.

For auto-rotation, see [Tablet PC#Automatic rotation](Tablet_PC.md#automatic-rotation).

## Power management

Battery functions like charging thresholds can be controlled using the script [tpacpi-bat](https://aur.archlinux.org/packages/tpacpi-bat/) (AUR) together with the kernel module [acpi_call](https://archlinux.org/packages/?name=acpi_call). The [TLP](TLP.md) power saving tool supports using acpi_call as backend for setting the thresholds as well.

After installing [iio-sensor-proxy](https://archlinux.org/packages/?name=iio-sensor-proxy) the device is immediately waking after suspending. The solution is to disable XHC in wake events:

```
# echo XHC > /proc/acpi/wakeup
```

## See also

- <https://www.thinkwiki.org/wiki/Category:Yoga_S1>
