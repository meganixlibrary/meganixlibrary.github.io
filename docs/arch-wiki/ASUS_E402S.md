---
title: "ASUS E402S"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/ASUS_E402S"
license: "GFDL-1.3-or-later"
categories: ["ASUS"]
revision: 845556
updated: "2025-08-29"
---

# ASUS E402S

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Wi-Fi | `168c:0036` | Yes |
| Sound | `8086:2284` | Yes |
| Bluetooth | `13d3:3423` | Yes |
| Touchpad | `0b05:0101` | Yes |
| Video | `10ec:8136` | Yes |
| Webcam | `04f2:5b2b` | Yes |
| Card reader | `10ec:5286` | Untested |
| Ethernet | `10ec:8136` | Yes |

## Firmware

This device is supported by [fwupd](Fwupd.md).

### Secure Boot

In order to boot any Linux operating system, navigate to BIOS, using escape, then the "Security" tab and set "[Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md)" to `Off`.

## Function keys

| Key | Visible?¹ | Marked?² | Effect |
|---|---|---|---|
| `Fn+F1` | Yes | Yes | `XF86Sleep3` |
| `Fn+F2` | Yes | Yes | `XF86RFKill3` |
| `Fn+F3` | Yes | No | `XF86Mail` |
| `Fn+F4` | Yes | No | `XF86WWW` |
| `Fn+F5` | Yes | Yes | `XF86MonBrightnessDown` |
| `Fn+F6` | Yes | Yes | `XF86MonBrightnessUp` |
| `Fn+F7` | Yes | Yes | `XF86ScreenSaver` |
| `Fn+F8` |  |  | unknown |
| `Fn+F9` | Yes | Yes | `XF86TouchpadToggle` |
| `Fn+F10` | Yes | Yes | `XF86AudioMute` |
| `Fn+F11` | Yes | Yes | `XF86AudioLowerVolume` |
| `Fn+F12` | Yes | Yes | `XF86AudioRaiseVolume` |

1. The key is visible via [xev(1)](https://man.archlinux.org/man/xev.1) (part of [xorg-xev](https://archlinux.org/packages/?name=xorg-xev)), [wev](https://archlinux.org/packages/?name=wev) on Wayland, and similar tools
2. The physical key has a symbol on it, which describes its function
3. `Fn+F1` and `Fn+F2` work without configuration, the others need to be configured in the window manager.
