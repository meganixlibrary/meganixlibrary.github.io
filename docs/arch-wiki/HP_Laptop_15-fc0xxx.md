---
title: "HP Laptop 15-fc0xxx"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/HP_Laptop_15-fc0xxx"
license: "GFDL-1.3-or-later"
categories: ["HP"]
revision: 878561
updated: "2026-06-08"
---

# HP Laptop 15-fc0xxx

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Graphics | `1002:1506` | Yes |
| Wi-Fi | `10ec:b85b` | Yes |
| Bluetooth | `10ec:b85b` | Yes |
| Webcam |  | Yes |
| Audio | `1022:15e3` | Yes |
| Touchpad |  | Yes |

This page covers the installation and configuration of the **HP Laptop 15-fc0xxx**.

## Installation

This laptop ships with [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md) enabled. It must be disabled in the BIOS (accessed via `F10`) to boot the Arch Linux ISO.

## Graphics

The [AMDGPU](AMDGPU.md) driver is required. For optimal performance, install the [mesa](https://archlinux.org/packages/?name=mesa) and [vulkan-radeon](https://archlinux.org/packages/?name=vulkan-radeon) packages.

## Firmware

The [amd-ucode](https://archlinux.org/packages/?name=amd-ucode) package is required for CPU stability. It is also highly recommended to ensure [linux-firmware](https://archlinux.org/packages/?name=linux-firmware) is installed for Wi-Fi and Bluetooth support.

## Network

The Realtek `RTL8852BE` is supported by the kernel-tree driver `rtw89_8852be`. If performance is unstable or Wi-Fi 6 issues occur, consider testing the [rtw89-dkms-git](https://aur.archlinux.org/packages/rtw89-dkms-git/) (AUR) package from the AUR.

## Audio

Audio works out of the box using [pipewire](https://archlinux.org/packages/?name=pipewire) and [wireplumber](https://archlinux.org/packages/?name=wireplumber).

## Function keys

| Key | Visible? | Function | Command |
|---|---|---|---|
| `F5` | Yes | Mute | `XF86AudioMute` |
| `F6` | Yes | Volume Down | `XF86AudioLowerVolume` |
| `F7` | Yes | Volume Up | `XF86AudioRaiseVolume` |
| `F8` | Yes | Mic Mute | `XF86AudioMicMute` |
| `F2` | Yes | Brightness Down | `XF86MonBrightnessDown` |
| `F3` | Yes | Brightness Up | `XF86MonBrightnessUp` |
