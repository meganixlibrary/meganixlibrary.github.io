---
title: "Lenovo ThinkPad X13 Yoga (Gen 2)"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_ThinkPad_X13_Yoga_(Gen_2)"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 872212
updated: "2026-04-26"
---

# Lenovo ThinkPad X13 Yoga (Gen 2)

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad |  | Yes |
| Keyboard |  | Yes |
| Webcam | `04f2:b6ea` | Yes |
| Bluetooth |  | Yes |
| Audio |  | Yes |
| Wi-Fi | `8086:a0f0` | Yes |
| Fingerprint reader | `06cb:00f9` | Yes |
| WWAN | `1eac:1001` | Yes |
| Smartcard reader | `058f:9540` | Yes |
| Touchscreen |  | Yes |
| Digitizer Pen |  | Yes |
| Accelerometer |  | Yes |
| Trackpoint |  | Yes |
| Infrared camera |  | Untested |

This is the second generation of the Lenovo Thinkpad X13 Yoga, an Intel based 2-in-1 laptop with a 13.3 inch touch screen, that was introduced in February 2021. The laptop screen can be folded over transforming the device in a tablet like device, and it comes with a stylus as an extra form of input. It uses the Intel Iris Xe graphics card and the 11th generation of Intel processors.

## Accessibility

The UEFI setup utility presents modern graphic and mouse support. You can switch back to the classic text-mode user interface from withing the setup utility in order to increase compatibility with screen readers. A sighted person should support with changing this setting. The modern graphical mode is the factory default.

## Firmware

[In August of 2018 Lenovo has joined](https://blogs.gnome.org/hughsie/2018/08/06/please-welcome-lenovo-to-the-lvfs/) the [Linux Vendor Firmware Service (LVFS)](https://fwupd.org/) project, which enables firmware updates from within the OS. BIOS updates (and possibly other firmware such as the Thunderbolt controller) can be queried for and installed through [fwupd](Fwupd.md).

## Installation

Disable [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md) in the BIOS to boot from a USB stick.

## Audio

This laptop requires [Sound Open Firmware](Advanced_Linux_Sound_Architecture.md#firmware) in order for the soundcard to work.

## Fingerprint reader

See [fprint](Fprint.md).

## Accelerometer

See [Tablet PC#Automatic rotation](Tablet_PC.md#automatic-rotation).

## Function keys

| Key | Visible?¹ | Marked?² | Effect |
|---|---|---|---|
| `Fn` | Yes | No | XF86WakeUp (when held) |
| `Fn+Esc` | No | Yes | Enables Fn lock |
| `F1` | Yes | Yes | `XF86AudioMute` |
| `F2` | Yes | Yes | `XF86AudioLowerVolume` |
| `F3` | Yes | Yes | `XF86AudioRaiseVolume` |
| `F4` | Yes | Yes | `XF86MicMute` |
| `F5` | Yes | Yes | `XF86MonBrightnessUp` |
| `F6` | Yes | Yes | `XF86MonBrightnessDown` |
| `F7` | Yes | Yes | `XF86Display` |
| `F8` | Yes | Yes | `XF86WLAN` |
| `F9` | No | Yes |  |
| `F10` | No | Yes |  |
| `F11` | No | Yes |  |
| `F12` | Yes | Yes | `XF86Favorites` |
| `Fn+End` | Yes | Yes | `Insert` |
| `Fn+4` | Yes | No | `XF86Sleep` |
| `Fn+P` | Yes | No | `Pause` |
| `Fn+P` | Yes | No | `Scroll_Lock` |
| `Fn+S` | Yes | No | `Alt_L` |
| `Fn+B` | Yes | No | `Ctrl_L` |
| `Fn+Space` | No | Yes | Changes keyboard backlight |
| `Fn+Print` | Yes | Yes | `XF86SelectiveScreenshot` |
| `Fn+Left` | Yes | No | `Home` |
| `Fn+Right` | Yes | No | `End` |

1. The key is visible to `xev` and similar tools
2. The physical key has a symbol on it, which describes its function
