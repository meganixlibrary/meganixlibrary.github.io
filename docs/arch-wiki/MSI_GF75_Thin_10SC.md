---
title: "MSI GF75 Thin 10SC"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/MSI_GF75_Thin_10SC"
license: "GFDL-1.3-or-later"
categories: ["MSI"]
revision: 845611
updated: "2025-08-29"
---

# MSI GF75 Thin 10SC

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU (NVIDIA) | `10de:1f9d` | Yes |
| GPU (Intel) | `8086:9bc4` | Yes |
| Webcam | `5986:211c` | Yes |
| Audio | `8086:06c8` | Yes |
| Wi-Fi | `8086:06f0` | Yes |
| Ethernet | `10ec:8168` | Untested |
| Bluetooth | `8087:0026` | Untested |
| Touchpad |  | Partial |
| Keyboard |  | Yes |
| Speakers |  | Yes |

## Firmware

Press `F2` to enter BIOS menu.

You can swap `Fn` and `Super` keys.

[Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md) can be disabled from the *Security* tab.

## Function keys

| Key | Visible? | Marked? | Effect |
|---|---|---|---|
| `Fn+F2` | Yes | Yes | Output switching |
| `Fn+F3` | No | Yes |  |
| `Fn+F4` | No | Yes |  |
| `Fn+F5` | No | Yes |  |
| `Fn+F6` | Yes | Yes | Switch state of webcam |
| `Fn+F7` | No | Yes |  |
| `Fn+F10` | No | Yes |  |
| `Fn+F12` | Yes | Yes | XF86Sleep |
| `Fn+Left` | Yes | Yes | XF86AudioLowerVolume |
| `Fn+Right` | Yes | Yes | XF86AudioRaiseVolume |
| `Fn+Up` | Yes | Yes | XF86MonBrightnessUp |
| `Fn+Down` | Yes | Yes | XF86MonBrightnessDown |
| `Fn+Num_0` | Yes | Yes | XF86AudioMute |
| `Fn+Num_Minus` | No | Yes | Raise keyboard backlight |
| `Fn+Num_Plus` | No | Yes | Decrease keyboard backlight |

## Webcam

Webcam works out of the box with the `uvcvideo` [kernel module](Kernel_module.md).

> **Note:** Do not forget to turn on the webcam with `Fn+F6`!

## See also

- <https://linux-hardware.org/?probe=3d501c56aa>
