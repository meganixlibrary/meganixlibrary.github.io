---
title: "Lenovo ThinkPad E14 Gen 3 (AMD)"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_ThinkPad_E14_Gen_3_(AMD)"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 845890
updated: "2025-09-01"
---

# Lenovo ThinkPad E14 Gen 3 (AMD)

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad |  | Yes |
| Keyboard |  | Yes |
| Trackpoint |  | Yes |
| GPU | `1002:164c` | Yes |
| Webcam | `04f2:b725` | Yes |
| Ethernet | `10ec:8168` | Yes |
| Bluetooth | `8087:0029` | Yes |
| Audio | `1022:15e3` | Yes |
| Wi-Fi | `8086:2723` | Yes |
| Fingerprint reader | `27c6:5503` | No |

## Function keys

Unlike the [E14 Gen2 (AMD)](Lenovo_ThinkPad_E14_Gen_2_(AMD).md), function keys work out of the box.

| Special Key | Visible?¹ | Marked?² | Effect |
|---|---|---|---|
| `Fn` | Yes | Yes | XF86WakeUp |
| `Fn+F1` | Yes | Yes | XF86AudioMute |
| `Fn+F2` | Yes | Yes | XF86AudioLowerVolume |
| `Fn+F3` | Yes | Yes | XF86AudioRaiseVolume |
| `Fn+F4` | Yes | Yes | XF86AudioMicMute |
| `Fn+F5` | Yes | Yes | XF86MonBrightnessDown |
| `Fn+F6` | Yes | Yes | XF86MonBrightnessUp |
| `Fn+F7` | Yes | Yes | XF86Display |
| `Fn+F8` | Yes | Yes | XF86WLAN |
| `Fn+F9` | Yes | Yes | XF86NotificationCenter |
| `Fn+F10` | Yes | Yes | XF86PickupPhone |
| `Fn+F11` | Yes | Yes | XF86HangupPhone |
| `Fn+F12` | Yes | Yes | XF86Favorites |
| `Fn+Space` | No | Yes | Cycle Keyboard Backlight |
| `Fn+Escape` | No | Yes | Function Lock |

1. The key is visible to `xev` and similar tools
2. The physical key has a symbol on it, which describes its function

## Firmware

[fwupd](Fwupd.md) does not support this device yet.

## Intel Wi-Fi 6 AX200

For models with the Intel AX200 wireless adapter, the interface can engage in power saving when running on battery which increases network latency.

To avoid this issue, you can disable power saving by following the instructions in [Power management#Network interfaces](Power_management.md#network-interfaces).
