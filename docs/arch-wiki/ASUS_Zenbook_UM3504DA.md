---
title: "ASUS Zenbook UM3504DA"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/ASUS_Zenbook_UM3504DA"
license: "GFDL-1.3-or-later"
categories: ["ASUS"]
revision: 830918
updated: "2025-04-05"
---

# ASUS Zenbook UM3504DA

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad |  | Yes |
| Keyboard |  | Yes |
| SSD | `02:00.0` | Yes |
| GPU | `73:00.0` | Yes |
| Webcam | `3277:0033` | Yes |
| Wi-Fi/Bluetooth | `0489:e0e2` | Yes |
| Audio | `73:00.6` | Yes |

## Wi-Fi/Bluetooth adapter

Mediatek MT7922 card has some issues such as high ping or being unable to connect to some 5Ghz networks or having high ping (up to 20ms) on kernel version newer than 6.1. The solution for this particular problem was implemented in March of 2024 with the new [firmware](https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/commit/mediatek?id=8f08053b2a7474e210b03dbc2b4ba59afbe98802). No new issues were encountered on that version.

## Battery charge treshold

Asus's smarty battery charging is working. Battery will stop charging once when it reaches values designed in `/sys/class/power_supply/BAT0/charge_control_end_threshold` However, once when the designed value is reached, system will correctly report `Connected, Not Charging` status, but the value will be offset by 1 (e.g. 79% will be displayed instead of 80%). Unfortunately, charge treshold is automatically set to 100% on boot, this may be solved with [systemd](Systemd.md) service: refer to [Laptop/ASUS#Battery charge threshold](Laptop/ASUS.md#battery-charge-threshold)

## Function keys

| Key | Visible | Marked | Effect |
|---|---|---|---|
| `Fn+Esc` | No | Yes | Enables Fn lock |
| `Fn+F1` | Yes | Yes | `XF86AudioMute` |
| `Fn+F2` | Yes | Yes | `XF86AudioLowerVolume` |
| `Fn+F3` | Yes | Yes | `XF86AudioRaiseVolume` |
| `Fn+F4` | Yes | Yes | `XF86MonBrightnessDown` |
| `Fn+F5` | Yes | Yes | `XF86MonBrightnessUp` |
| `Fn+F6` | Yes | Yes | `XF86TouchpadToggle` |
| `Fn+F7` | No | Yes | Toggles keyboard backlight level (three stages) |
| `Fn+F8` | No | Yes |  |
| `Fn+F9` | Yes | Yes | `XF86AudioMicMute` |
| `Fn+F10` | Yes | Yes | `XF86WebCam` |
| `Fn+F11` | No | Yes |  |
| `Fn+F12` | Yes | Yes | `XF86Launch` |

## Known issues

There are some issues on this laptop (observed on kernels 6.5, 6.7 - 6.8 untested on other version )

- Laptop will suddenly jump to 100% usage on both fans, only solution is forceful shutdown (pressing Power button for 40 second). Also, it is unresponsive to REISUB or any other keyboard shortcut in that state.
- While powered on, CPU fan will sometimes turn on to 5000 - 6000 RPM for a few seconds, even when it is not under load, and temperatures are under 35°C.
