---
title: "Lenovo ThinkPad E14 Gen 4 (AMD)"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_ThinkPad_E14_Gen_4_(AMD)"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 831370
updated: "2025-04-06"
---

# Lenovo ThinkPad E14 Gen 4 (AMD)

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad |  | Yes |
| Keyboard |  | Yes |
| Trackpoint |  | Yes |
| GPU |  | Yes |
| Webcam | `04f2:b758` | Yes |
| Ethernet |  | Yes |
| Bluetooth | `0489:e0cd` | Yes |
| Audio |  | Yes |
| Wireless |  | Yes |
| Fingerprint reader | `10a5:9800` | Yes |

## Fingerprint reader

The fingerprint reader is not currently supported by libfprint [link](https://fprint.freedesktop.org/supported-devices.html). Install [libfprint-fpcmoh-git](https://aur.archlinux.org/packages/libfprint-fpcmoh-git/) (AUR) to add the proprietary Lenovo driver to libfprint.

## Function keys

Both the function lock and `Fn+F1` (`XF86AudioMute`) have indicator lights.

| Key | Visible?¹ | Marked?² | Effect |
|---|---|---|---|
| `Fn` | Yes | No | `XF86WakeUp` |
| `Fn+F1` | Yes | Yes | `XF86AudioMute` |
| `Fn+F2` | Yes | Yes | `XF86AudioLowerVolume` |
| `Fn+F3` | Yes | Yes | `XF86AudioRaiseVolume` |
| `Fn+F4` | Yes | Yes | `XF86AudioMicMute` |
| `Fn+F5` | Yes | Yes | `XF86MonBrightnessDown` |
| `Fn+F6` | Yes | Yes | `XF86MonBrightnessUp` |
| `Fn+F7` | Yes | Yes | `XF86Display` |
| `Fn+F8` | Yes | Yes | `XF86WLAN` |
| `Fn+F9` | Yes | Yes | `XF86NotificationCenter` |
| `Fn+F10` | Yes | Yes | `XF86PickupPhone` |
| `Fn+F11` | Yes | Yes | `XF86HangupPhone` |
| `Fn+F12` | Yes | Yes | `XF86Favorites` |
| `Fn+Escape` | No | Yes | Function lock |

1. The key is visible to `xev` and similar tools.
2. The physical key has a symbol on it, which describes its function.
