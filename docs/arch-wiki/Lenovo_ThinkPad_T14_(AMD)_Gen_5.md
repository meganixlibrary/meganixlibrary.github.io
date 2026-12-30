---
title: "Lenovo ThinkPad T14 (AMD) Gen 5"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_ThinkPad_T14_(AMD)_Gen_5"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 843425
updated: "2025-08-11"
---

# Lenovo ThinkPad T14 (AMD) Gen 5

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad | `06CB:00f9` | Yes |
| Keyboard |  | Yes |
| GPU | `1002:1900` | Yes |
| Webcam | `5986:1199` | Yes |
| Ethernet | `10EC:8168` | Yes |
| Bluetooth | `10AB:9309` | Yes |
| Audio | `1002:1640` | Yes |
| Wi-Fi | `17CB:1103` | Yes |

Also see [Lenovo ThinkPad P14s (AMD) Gen 5](Lenovo_ThinkPad_P14s_(AMD)_Gen_5.md) (same hardware, different model name).

## Firmware

### Suspend

Only `s2idle` is supported. There is no BIOS option to enable or switch to `S3` sleep.

## Function keys

By default `Fn lock` is not active and to access the `F1` to `F12` keys you have to press `Fn+key`

| Key | Visible? ¹ | Marked? ² | Effect |
|---|---|---|---|
| `Fn` | Yes | Yes | `XF86WakeUp` |
| `Fn+Esc` | No | Yes | Enables Fn lock |
| `Fn+F1` | Yes | Yes | `XF86AudioMute` |
| `Fn+F2` | Yes | Yes | `XF86AudioLowerVolume` |
| `Fn+F3` | Yes | Yes | `XF86AudioRaiseVolume` |
| `Fn+F4` | Yes | Yes | `XF86AudioMicMute` |
| `Fn+F5` | Yes | Yes | `XF86MonBrightnessDown` |
| `Fn+F6` | Yes | Yes | `XF86MonBrightnessUp` |
| `Fn+F7` | Yes | Yes | `XF86Display` |
| `Fn+F8` | No | Yes | Effect unknown. Marked with `Mode` |
| `Fn+F9` | Yes | Yes | `Print` |
| `Fn+F10` | Yes | Yes | `XF86SelectiveScreenshot` |
| `Fn+F11` | Yes | Yes | `NoSymbol` |
| `Fn+F12` | Yes | Yes | `XF86Favorites` |
| `Fn+Right Super` | Yes | Yes | `Menu` |
| `Fn+Space` | No | Yes | Toggle keyboard backlight |
| `Fn+Left` | Yes | No | `Home` |
| `Fn+Right` | Yes | No | `End` |
| `Fn+Right Shift` | Yes | No | `XF86Launch3` |
| `Fn+N` | Yes | No | `NoSymbol` |
| `Fn+K` | Yes | No | `Scroll_Lock` |
| `Fn+P` | Yes | No | `Pause` |
| `Fn+Tab` | Yes | No | `XF86FullScreen` |
| `Fn+4` | Yes | No | `XF86Sleep` |

1. The key is visible to `wev` and similar tools.
2. The physical key has a symbol on it, which describes its function.

## Wi-Fi

The Qualcomm Wi-Fi 7 chip is supported by most recent kernels, but [iwd](https://archlinux.org/packages/?name=iwd) needs a specific config value to work [\[1\]](https://bugzilla.kernel.org/show_bug.cgi?id=218733):

`/etc/iwd/main.conf`
```
[General]
ControlPortOverNL80211=false
```
