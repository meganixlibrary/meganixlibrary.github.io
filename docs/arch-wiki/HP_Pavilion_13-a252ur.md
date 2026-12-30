---
title: "HP Pavilion 13-a252ur"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/HP_Pavilion_13-a252ur"
license: "GFDL-1.3-or-later"
categories: ["HP"]
revision: 886584
updated: "2026-10-01"
---

# HP Pavilion 13-a252ur

|  |  |
|---|---|
| **Device** | **Working** |
| Graphics | Yes |
| Audio | No internal mic |
| Ethernet | Yes |
| Wi-Fi | Yes |
| Bluetooth | Yes |
| Touchpad | Yes |
| Card reader | Yes |
| Webcam | Yes |

Hardware Information:

- Intel Core i5-5200U (Broadwell)
- 8GB RAM (Up to 16GB)
- Intel HD Graphics 5500
- 128GB SSD
- 1366x768 HD Display
- Touch screen
- Tablet mode
- Dual Speakers
- 2 USB 3.0, single USB 2, HDMI port
- Broadcom BCM43142 ( Wi-Fi + Bluetooth )

## Installation

You have to disable [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md). repeatedly press `F10` during boot to bring up the BIOS setup, navigate to the boot section and disable Secure Boot.

To prevent the system from booting in Legacy mode, it is also recommended to disable CSM/Legacy mode.

## Wi-Fi

Install the [broadcom-wl](Broadcom_wireless.md#broadcom-wl) driver.

## Bluetooth

For Bluetooth driver install [broadcom-bt-firmware](https://aur.archlinux.org/packages/broadcom-bt-firmware/) (AUR) package.

## Tablet mode

> **This article or section is a candidate for merging with [Tablet PC](Tablet_PC.md).** **Notes:** Most of the content belong on the generic page. (Discuss in [Talk:HP Pavilion 13-a252ur](https://wiki.archlinux.org/title/Talk:HP_Pavilion_13-a252ur))

Keyboard disables and enables out of the box. However, for touchpad it is necessary to create udev rule:

`/etc/udev/hwdb.d/90-custom-keys.hwdb`
```
evdev:atkbd:dmi:*
  KEYBOARD_KEY_d7=!f22
  KEYBOARD_KEY_d8=!f23
```

### KDE Plasma

In [KDE Plasma](KDE/installation.md#plasma) 5 it works out of the box.

### Sway

Create `~/.config/sway/config.d/tablet_mode.conf` file

`~/.config/sway/config.d/tablet_mode.conf`
```
# Tablet mode
bindcode 200 input type:touchpad events enabled
bindcode 201 input type:touchpad events disabled
```

In addition, [squeekboard](https://archlinux.org/packages/?name=squeekboard) (with [sway-git](https://aur.archlinux.org/packages/sway-git/) (AUR) and [wlroots-git](https://aur.archlinux.org/packages/wlroots-git/) (AUR)) supports auto show/hide feature, and to enable it when using tablet mode, change the config to

`~/.config/sway/config.d/tablet_mode.conf`
```
# Tablet mode
bindcode 200 input type:touchpad events enabled, exec 'killall squeekboard'
bindcode 201 input type:touchpad events disabled, exec 'squeekboard &'
```

## Kernel parameters

For tablet mode to work correctly, add `acpi_osi=!` as a [kernel parameter](Kernel_parameters.md).
