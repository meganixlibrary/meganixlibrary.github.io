---
title: "AYA NEO 2021"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/AYA_NEO_2021"
license: "GFDL-1.3-or-later"
categories: ["Ultra-mobile PC"]
revision: 867330
updated: "2026-02-25"
---

# AYA NEO 2021

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Display |  | Yes |
| Touchscreen |  | Yes |
| GPU | `1002:0123` | Yes |
| GPU (Pro) | `1002:1636` | Yes |
| Wi-Fi | `14c3:7961` | Yes |
| Wi-Fi (Pro) | `14c3:0608` | Yes |
| Bluetooth | `0e8d:7961` | Yes |
| Bluetooth (Pro) | `0e8d:0608` | Yes |
| Audio | `8086:9dc8` | Yes |
| Gamepad | `045e:028e` | Yes |
| Gyro/IMU | `10EC:5280` | Yes |

## Display

The integrated 800x1280 display is a portrait tablet display that is displayed in a landscape orientation without software correction.

## Controller

The built-in controller registers as an Xbox360 controller. A linear vibration motor exists and is functional using the xpad_noone driver.

## Bluetooth

Bluetooth on the non-Pro is working as of 5.15.12 (possibly earlier) for the AMD RZ608, which is a re-badged Mediatek MT7921E. The Pro model uses the Mediatek MT7921K and requires the workaround posted in the Wireless section below to work.

## Wireless

The Wi-Fi module is the AMD RZ608, which is a re-badged Mediatek MT7921E for the regular model, and a Mediatek MT7921K for the pro model. The Wireless module does not handle power state changes well and will fail to return to operation after system resume. the [rz608-fix-git](https://aur.archlinux.org/packages/rz608-fix-git/) (AUR) package resolves this issue by unloading the kernel driver at sleep and reloading it at resume.

## Function keys

> **This article or section needs expansion.** **Reason:** List all the physical keys and their effects if any, e.g. see [Steam Deck#Function keys](Steam_Deck.md). (Discuss in [Talk:AYA NEO 2021](https://wiki.archlinux.org/title/Talk:AYA_NEO_2021))

The front of the device has 4 special keys on the bottom right that are mapped through an additional USB keyboard device:

| Key | Visible?¹ | Marked?² | Effect |
|---|---|---|---|
| `WIN` | Yes | Yes | Inputs `Super` |
| `ESC` | Yes | Yes | Inputs `Esc` |
| `KB` | Yes | Yes | Inputs `Ctrl+Super+O` (Opens the virtual keyboard on Windows)³ |
| `TM` | Yes | Yes | Inputs `Ctrl+Alt+Del` (Opens the Task Manager on Windows)⁴ |

1. The key is visible to `xev` and similar tools
2. The physical key has a symbol on it, which describes its function
3. KB key cannot be mapped to toggling the OSK on [Gnome Shell](GNOME.md). A [feature request](https://gitlab.gnome.org/GNOME/gnome-shell/-/issues/4927) has been opened for it.
4. Prompts to shutdown the machine on [Gnome Shell](GNOME.md)

It is possible to remap the keys to button codes using [python-evdev](https://archlinux.org/packages/?name=python-evdev).

## See also

- Product page: <https://www.ayaneo.com/goods/6781273145498>
- Hardware probe of AYA NEO 2021: <https://linux-hardware.org/?probe=e87776a955>
- Hardware probe of AYA NEO Founder's Edition: <https://linux-hardware.org/?computer=2c83d8545bd7>
