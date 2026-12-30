---
title: "Panasonic CF-SX3"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Panasonic_CF-SX3"
license: "GFDL-1.3-or-later"
categories: ["Panasonic"]
revision: 861613
updated: "2026-01-16"
---

# Panasonic CF-SX3

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Keyboard | `PS/2` | Yes |
| Touchpad | `PS/2` | Yes |
| Webcam | `5986:0297` | Untested |
| GPU | `8086:0a16` | Yes |
| Webcam | `5986:0297` | Yes |
| Ethernet | `8086:155a` | Yes |
| Bluetooth | `8087:07dc` | Yes |
| Audio | `8086:02c8` | Yes |
| Wi-Fi | `8086:08b1` | Yes |

## Audio

Requires [Sound Open Firmware](Advanced_Linux_Sound_Architecture.md#firmware) to fully function.

## Backlight

Need manually configuring kernel parameter to functioning.

See [Backlight#Kernel command-line options](Backlight.md#kernel-command-line-options).

## Burning DVD DL

When burning DVD DL, growisofs may encounter errors. Use cdrecord instead, see [Optical disc drive#BD-R DL 50GB errors on trying to burn second layer](Optical_disc_drive.md#bd-r-dl-50gb-errors-on-trying-to-burn-second-layer):

```
$ cdrecord speed=2 dev=/dev/sr0 /path/to/iso
```

## Function keys

| Key | Visible? | Marked? | Effect |
|---|---|---|---|
| `Fn+F1` | Yes | Yes | `XF86MonBrightnessDown` |
| `Fn+F2` | Yes | Yes | `XF86MonBrightnessUp` |
| `Fn+F3` | Yes | Yes | `XF86Display` |
| `Fn+F4` | Yes | Yes | `XF86AudioMute` |
| `Fn+F5` | Yes | Yes | `XF86AudioLowerVolume` |
| `Fn+F6` | Yes | Yes | `XF86AudioRaiseVolume` |
| `Fn+F7` | Yes | Yes | `XF86Sleep` |
| `Fn+F8` | Yes | Yes | `XF86Launch1` |
| `Fn+F9` | Yes | Yes | `XF86Battery` |
| `Fn+F10` | Yes | Yes | `XF86Suspend` |
| `Fn+F11` | No | Yes | `SysRq` |
| `Fn+F12` | No | Yes | `PrtSc` |
| `Fn+NumLk` | Yes | Yes | `ScrLk` |
| `Fn+Ins` | Yes | Yes | `Pause` |
| `Fn+Del` | Yes | Yes | `Break` |
| `Fn+Up` | Yes | Yes | `PgUp` |
| `Fn+Down` | Yes | Yes | `PgDn` |
| `Fn+Left` | Yes | Yes | `Home` |
| `Fn+Right` | Yes | Yes | `End` |
| `Fn+Bacspace` | Yes | Yes | `Ctrl+Alt+Del` |

## See also

- [Panasonic CF-SV9](Panasonic_CF-SV9.md)
