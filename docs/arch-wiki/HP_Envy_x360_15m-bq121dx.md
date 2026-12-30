---
title: "HP Envy x360 15m-bq121dx"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/HP_Envy_x360_15m-bq121dx"
license: "GFDL-1.3-or-later"
categories: ["HP"]
revision: 885871
updated: "2026-09-18"
---

# HP Envy x360 15m-bq121dx

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU |  | Yes |
| Wi-Fi |  | Yes |
| Bluetooth | `0bda:b00b` | Yes |
| Audio |  | Yes |
| Touchpad |  | Yes |
| Camera | `0bda:58e6` | Yes |
| IR Camera |  | Yes |
| Card reader | `05e3:0608` | Yes |
| Sensors | `0483:91d1` | Yes |
| Touchscreen |  | Yes |
| NVMe slot |  | Yes |
| TPM |  | No |
| Microphone |  | Yes |

The HP Envy x360 15m-bq121dx was released in 2017 and has an AMD Ryzen 5 2500U CPU with an integrated Radeon Vega 8 GPU, 8GB of RAM and a 1080p touchscreen display. It can be upgraded to have 16GB of RAM, an NVMe SSD and a SATA SSD for faster system speeds.

## Installation

This laptop has [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md) enabled by default. To start the installer you need to disable it in the UEFI. Then you can just boot the installer in UEFI mode and just install like a normal UEFI system. You can start using Secure Boot in Linux via [Unified Extensible Firmware Interface/Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md).

## Battery and power management

Comes with a 55.8Wh battery, with [TLP](TLP.md) enabled, yields about 3 hours of battery life under light usage, like watching YouTube in Full HD and doing light office work. Under heavy load, like gaming, battery life lasts up to 1 hour.

## Audio

The *Bang & Olufsen* top soundbar works out of the box and it requires no configuration. The volume rocker also works correctly.

## Storage

Built-in NVMe drive works with advertised speed. Blockdevices are located at `/dev/nvme0n1p*`.

## Orientation sensor

You currently need to install [iio-sensor-proxy](https://archlinux.org/packages/?name=iio-sensor-proxy) and reboot to make the orientation sensor work. If you are using [GNOME](GNOME.md), you will need to additionally install [gnome-shell-extension-screen-autorotate](https://aur.archlinux.org/packages/gnome-shell-extension-screen-autorotate/) (AUR).

## Accessibility

> **Note:** Blind users may need to request the help of a sighted person to change firmware settings.

The laptop comes with the standard UEFI firmware setup.

The laptop comes with backlit keys, working out of the box.

The mute LED button does not work and currently has no working solution.

## Firmware

*System Firmware* and *UEFI dbx* fields can be updated and are supported by [fwupd](Fwupd.md).

## Troubleshooting

### Freezes

On some particular model of motherboards, the laptop freezes randomly (e.g. when surfing on Youtube). A workaround is to set these [kernel parameters](Kernel_parameters.md): `idle=nomwait rcu_nocbs=0-7`.

### Touchscreen

When using dual booting with Windows, the journalctl may show: `IRQ 7: nobody cared.` and may make the touchscreen and/or the AMD sensors not work properly. One common fix is to add to the [kernel parameters](Kernel_parameters.md) `noirqdebug`. Adding this parameter use more CPU than usual, consumes more energy and may break suspend and shutdown.

This is currently an active bug that has not been solved yet. For more information follow [this](https://bugzilla.kernel.org/show_bug.cgi?id=201817) thread on Bugzilla.

A workaround instead of using the `noirqdebug` flag, you can log in into Windows, hibernate and then log in into Linux.

## Function keys

| Key | Visible? | Marked? | Effect |
|---|---|---|---|
| `Fn+F1` | Yes | Yes | No effect (Windows help key) / GNOME Help |
| `Fn+F2` | Yes | Yes | `XF86MonBrightnessDown` |
| `Fn+F3` | Yes | Yes | `XF86MonBrightnessUp` |
| `Fn+F4` | Yes | Yes | `Super_L` |
| `Fn+F5` | Yes | Yes | Turn on and off `backlight` |
| `Fn+F6` | Yes | Yes | `XF86AudioMute` |
| `Fn+F7` | Yes | Yes | `XF86AudioLowerVolume` |
| `Fn+F8` | Yes | Yes | `XF86AudioRaiseVolume` |
| `Fn+F9` | Yes | Yes | `XF86AudioPrev` |
| `Fn+F10` | Yes | Yes | `XF86AudioPlay` |
| `Fn+F11` | Yes | Yes | `XF86AudioNext` |
| `Fn+F12` | Yes | Yes | `XF86RFKill` |
