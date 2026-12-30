---
title: "HP Laptop 14-fq0xxx"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/HP_Laptop_14-fq0xxx"
license: "GFDL-1.3-or-later"
categories: ["HP"]
revision: 831017
updated: "2025-04-05"
---

# HP Laptop 14-fq0xxx

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Bluetooth | `0bda:b00a` | Yes |
| Webcam | `05c8:0238` | Yes\* |
| Wi-Fi | `10ec:c821` | Yes\* |
| GPU | `1002:15d8` | Yes |
| TPM | – | Yes |
| SD-card reader | – | Yes |
| Audio | `1022:15e3` | Yes |

The HP 14-fq0xxx is a laptop featuring a 14" LCD Built-in Monitor, 4GB of RAM, 128 GB SATA 3 TLC M.2 SSD, a 640×360 HP Webcam and a AMD Athlon Silver 3050U (2) @ 2.30 GHz with AMD Radeon Vega Series/Radeon Vega Mobile Series Graphics.

## Installation

The wireless network adapter and integrated graphics require [linux-firmware](https://archlinux.org/packages/?name=linux-firmware).

AMD GPU graphics card; see [AMDGPU](AMDGPU.md) for [Vulkan](Vulkan.md) support and [Hardware video acceleration](Hardware_video_acceleration.md). ([vulkan-radeon](https://archlinux.org/packages/?name=vulkan-radeon) recommended)

The Webcam may require additional configuration or software such as [kamera](https://archlinux.org/packages/?name=kamera) to work.

## Accessibility

> **Note:** Blind users should request the help of a sighted person to change firmware settings.

The BIOS setup is a simple, text-based GUI, navigated with a keyboard. It does not expose many options apart from the standard time/date settings, and boot configuration.

To show a list of all available menus, press `Esc`.

To access the BIOS setup, press `F10`; To display the help menu, press `F1`.

To access the boot menu, press `F9`.

## Firmware

> **This article or section needs expansion.** **Reason:** The below maybe incomplete. (Discuss in [Talk:HP Laptop 14-fq0xxx](https://wiki.archlinux.org/title/Talk:HP_Laptop_14-fq0xxx))

[fwupd](Fwupd.md) does not support this device.

### Battery

The BIOS has a setting for reporting battery state to the OS; is disabled by default, if disabled only percentage will be reported to the OS.

### Secure Boot

Secure Boot works, tested with [sbctl](Unified_Extensible_Firmware_Interface/Secure_Boot/implementing-secure-boot.md#signing).

## Function keys

By default, keys `F1`-`F12` perform their alternative functions, and `Fn+Fx` is needed to press `Fx`, but there is a BIOS option to change this behavior. The following table assumes this setting was disabled.

| Key | Visible?¹ | Marked?² | Effect |
|---|---|---|---|
| `Fn+F2` | Yes | Yes | `XF86XF86MonBrightnessDown` |
| `Fn+F3` | Yes | Yes | `XF86MonBrightnessUp` |
| `Fn+F4` | Yes | Yes | `XF86Display` |
| `Fn+F6` | Yes | Yes | `XF86AudioMute` |
| `Fn+F7` | Yes | Yes | `XF86AudioLowerVolume` |
| `Fn+F8` | Yes | Yes | `XF86AudioRaiseVolume` |
| `Fn+F9` | Yes | Yes | `XF86AudioPrev` |
| `Fn+F10` | Yes | Yes | `XF86AudioPlay` |
| `Fn+F11` | Yes | Yes | `XF86AudioNext` |
| `Fn+F12` | Yes³ | Yes | `XF86RFKill` |

1. The key is visible to `xev` and similar tools.
2. The physical key has a symbol on it, which describes its function.
3. systemd handles this by default, but does not consume it.

## See also

[Linux Hardware Probe](https://linux-hardware.org/?probe=9bd0b2908b) for more detailed hardware information.
