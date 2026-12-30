---
title: "Lenovo ThinkPad X1 Yoga (Gen 5)"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_ThinkPad_X1_Yoga_(Gen_5)"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 873394
updated: "2026-05-09"
---

# Lenovo ThinkPad X1 Yoga (Gen 5)

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad |  | Yes |
| TrackPoint |  | Yes |
| Keyboard |  | Yes |
| Video | `8086:9b41` | Yes |
| Webcam | `04f2:b6cb` | Yes |
| Ethernet | `8086:0d4f` | Yes |
| Bluetooth | `8087:0026` | Yes |
| Wi-Fi | `8086:02f0` | Yes |
| Audio | `8086:02c8` | Yes |
| Touchscreen and Digitizer | `056a:51b8` | Yes |
| Mobile broadband |  | Untested |
| Fingerprint reader | `06cb:00bd` | Yes |
| NFC |  | Untested |

## Firmware

### Updates

[In August of 2018 Lenovo has joined](https://blogs.gnome.org/hughsie/2018/08/06/please-welcome-lenovo-to-the-lvfs/) the [Linux Vendor Firmware Service (LVFS)](https://fwupd.org/) project, which enables firmware updates from within the OS. BIOS updates (and possibly other firmware such as the Thunderbolt controller) can be queried for and installed through [fwupd](Fwupd.md).

### Enabling S3

The UEFI has two *Sleep State* options, called *Windows* and *Linux*, which you can find in at *Config > Power > Sleep State*. See [Power management/Suspend and hibernate](Power_management/Suspend_and_hibernate.md) for the explanation of the various sleep states.

Reboot and verify whether deep sleep is available, as explained in [Power management/Suspend and hibernate#Changing suspend method](Power_management/Suspend_and_hibernate.md#changing-suspend-method).

## Function keys

| Key | Visible?¹ | Marked?² | Effect |
|---|---|---|---|
| `Fn+B` | Yes | No | Break |
| `Fn+K` | No | No | ScrollLock |
| `Fn+P` | Yes | No | Pause |
| `Fn+S` | Yes | No | SysRq |
| `Fn+4` | Yes | No | Sleep |
| `Fn+Space` | No | Yes | Toggle keyboard backlight |
| `Fn+Left Arrow` | Yes | No | Home |
| `Fn+Right Arrow` | Yes | No | End |
| `Fn+Esc` | No | Yes | Toggle FnLock |
| `Fn+L` | No | No | Low power mode |
| `Fn+M` | No | No | Normal power mode |
| `Fn+H` | No | No | High power mode |
| `Fn+F1` | Yes | Yes | Mute speaker |
| `Fn+F2` | Yes | Yes | Decrease volume |
| `Fn+F3` | Yes | Yes | Increase volume |
| `Fn+F4` | Yes | Yes | Mute microphone |
| `Fn+F5` | Yes | Yes | Decrease brightness |
| `Fn+F6` | Yes | Yes | Increase brightness |
| `Fn+F7` | Yes | Yes | Switch video mode |
| `Fn+F8` | Yes | Yes | Disable Wi-Fi |
| `Fn+F9` | Yes | Yes | Notification center |
| `Fn+F10` | Yes | Yes | Pick up phone |
| `Fn+F11` | Yes | Yes | Hang up phone |
| `Fn+F12` | Yes | Yes | Bookmarks |
| `Fn+D` | No | No | Toggle display privacy mode |

1. The key is visible to `xev` and similar tools.
2. The physical key has a symbol on it, which describes its function.
