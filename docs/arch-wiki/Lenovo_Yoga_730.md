---
title: "Lenovo Yoga 730"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_Yoga_730"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 845942
updated: "2025-09-01"
---

# Lenovo Yoga 730

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad |  | Yes |
| Keyboard |  | Yes |
| Touchscreen |  | Yes |
| Stylus |  | Yes |
| GPU | `8086:3ea0` | Yes |
| Webcam | `5986:2115` | Yes |
| Bluetooth | `8087:0025` | Yes |
| Audio | `8086:9dc8` | Yes |
| Wi-Fi | `8086:2526` | Yes |
| Thunderbolt 3 |  | Yes |
| Fingerprint reader | `06cb:0081` | No |

## Installation

Press the Novo Button while a laptop is powered off and proceed to Boot Menu to boot from the installation media. If you're unsure of what the Novo Button is, refer to [Lenovo Yoga 730 User Guide](https://download.lenovo.com/consumer/mobiles_pub/yoga730-13ikb_yoga730-15ikb_yoga730-13iwl_yoga730-15iwl_ug_en_201809.pdf).

## Power and Performance management

To set the Battery Conservation Mode, see [Laptop/Lenovo#Battery conservation mode](Laptop/Lenovo/lenovo.md#battery-conservation-mode)

## Sensors

To work with sensors you need [iio-sensor-proxy](https://archlinux.org/packages/?name=iio-sensor-proxy). [thinkpad-yoga-scripts-git](https://aur.archlinux.org/packages/thinkpad-yoga-scripts-git/) (AUR) also provides service for ambient light sensor.

[iio-sensor-proxy](https://archlinux.org/packages/?name=iio-sensor-proxy) is not required to disable touchpad and keyboard when turning into tablet mode because it's managed by hardware. Needs clarification

## Function keys

| Key | Visible?¹ | Marked?² | Effect |
|---|---|---|---|
| `Fn+F1` | Yes | Yes | `XF86AudioMute` |
| `Fn+F2` | Yes | Yes | `XF86AudioLowerVolume` |
| `Fn+F3` | Yes | Yes | `XF86AudioRaiseVolume` |
| `Fn+F4` | Yes | Yes | `XF86AudioMicMute` |
| `Fn+F5` | Yes | Yes | `F5`, but sends both press and release instantly |
| `Fn+F6` | Yes | Yes | Toggles between `XF86TouchpadOn` and `XF86TouchpadOff` |
| `Fn+F7` | Yes | Yes | Airplane Mode Toggle |
| `Fn+F8` | Yes | Yes | `XF86WebCam` |
| `Fn+F9` | Yes | Yes | `Super+l` |
| `Fn+F10` | Yes | Yes | `Super+p` |
| `Fn+F11` | Yes | Yes | `XF86MonBrightnessDown` |
| `Fn+F12` | Yes | Yes | `XF86MonBrightnessUp` |
| `Fn+Space` | No³ | Yes | Cycles states of keyboard backlight |
| `Fn+Up` | Yes | Yes | `PageUp` |
| `Fn+Down` | Yes | Yes | `PageDown` |
| `Fn+Left` | Yes | Yes | `Home` |
| `Fn+Right` | Yes | Yes | `End` |
| `Fn+B` | Yes | No | `Pause` |
| `Fn+P` | Yes | No | `Pause` |
| `Fn+S` | Yes | No | `PrintScreen` |

1. The key is visible to `xev` and similar tools
2. The physical key has a symbol on it, which describes its function
3. Not visible in tools but still managed either by hardware or software

> **Note:** Inputs from backlight control keys are delayed on Linux. Windows does not share the same behavior.
