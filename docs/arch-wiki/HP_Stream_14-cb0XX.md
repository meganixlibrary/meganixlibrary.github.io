---
title: "HP Stream 14-cb0XX"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/HP_Stream_14-cb0XX"
license: "GFDL-1.3-or-later"
categories: ["HP"]
revision: 831038
updated: "2025-04-05"
---

# HP Stream 14-cb0XX

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU |  | Yes |
| Wireless |  | Yes |
| Bluetooth |  | Yes |
| Audio |  | Yes |
| Touchpad |  | Yes |
| Webcam | `04f2:b52d` | Yes |

This article contains configuration information about this laptop.

For a general overview of laptop-related articles and recommendations, see [Laptop](Laptop.md).

## Installation

Installation is traditional except that the internal storage device is an 30GB eMMC flash device, which is `/dev/mmcblk0`. When installing, account for the low storage space. A solution can be using [Btrfs](Btrfs.md) with compression (see [Btrfs#Compression](Btrfs/configuring-the-file-system.md#compression)).

## Function keys

> **Note:** Fn lock is enabled by default.

| Key | Visible? | Marked? | Effect |
|---|---|---|---|
| `F1` | Yes | Yes | `"Help" button` |
| `F2` | Yes | Yes | `XF86MonBrightnessDown` |
| `F3` | Yes | Yes | `XF86MonBrightnessRaise` |
| `F4` | Yes | Yes | `"Task View" button` |
| `F6` | Yes | Yes | `XF86AudioMute` |
| `F7` | Yes | Yes | `XF86AudioLowerVolume` |
| `F8` | Yes | Yes | `XF86AudioRaiseVolume` |
| `F9` | Yes | Yes | `"Previous" button` |
| `F10` | Yes | Yes | `"Play/Pause" button` |
| `F11` | Yes | Yes | `"Next" button` |
| `F12` | Yes | Yes | `"Airplane Mode" button` |
