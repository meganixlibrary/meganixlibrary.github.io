---
title: "MSI GS63VR"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/MSI_GS63VR"
license: "GFDL-1.3-or-later"
categories: ["MSI"]
revision: 831742
updated: "2025-04-12"
---

# MSI GS63VR

|  |  |  |  |
|---|---|---|---|
| **Device** | **[GS63-6RF](https://www.msi.com/Laptop/GS63VR-6RF-Stealth-Pro/Specification) (2016)** | **GS63 (2017)** | **[GS63-8RE](https://www.msi.com/Laptop/GS63-Stealth-8RE/Specification) (2018)** |
| CPU | Yes i7-6700HQ | Yes i7-7700HQ | Yes i7-8750H |
| Display | \-- | Full HD 120Hz/3ms | Full HD 120Hz/3ms |
| Intel IGU | Yes Intel HD Graphics 530 | Yes HD Graphics 630 (i915) | Yes Intel HD Graphics 630 |
| Nvidia GPU | Yes GTX 1060 | Yes GTX 1070 | Yes GTX 1060 |
| [Network](Network_configuration.md) | Yes | Yes | Yes |
| Atheros Wireless | Yes | Yes | Yes |
| [ALSA](Advanced_Linux_Sound_Architecture.md) | Yes | Yes | Yes |
| [Touchpad](Laptop.md#touchpad) | Manual | Yes | Yes |
| [Webcam](Webcam_setup.md) | Yes | Yes | Yes |
| Card Reader | Yes | mmc warning | Yes |
| [Power management](Power_management.md) | Yes | No | Yes |

The GS series of MSI laptops is considered to be a thin gaming laptop. Although it is not thin as ultrabooks, it is still very thin for a *gaming* laptop. As of October 5th 2017, the 2016 model works fine with the latest kernel. The 2017 model has a bug concerning the eDP LCD display. There is a fix from intel here: <https://github.com/freedesktop/drm-tip/commit/0501a3b0eb01ac2209ef6fce76153e5d6b07034e.patch> \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2023-05-06—HTTP 404\]

This issue was discussed in this thread: <https://bbs.archlinux.org/viewtopic.php?id=230541>

## Installation

Standard installation works flawlessly per the [Installation guide](https://wiki.archlinux.org/title/Installation_guide).

## Drivers

### Nvidia/Optimus

It is possible to use [Bumblebee](Bumblebee.md) to make the Nvidia GPU in this laptop usable. In order to avoid issues caused by the BIOS in the GS63VR when using bbswitch, add `acpi_osi=! acpi_osi="Windows 2009"` to the kernel options at boot (per [NVIDIA Optimus#Lockup issue (lspci hangs)](NVIDIA_Optimus.md#lockup-issue-lspci-hangs)).

For HDMI/DP ouput: [Bumblebee#Output wired to the NVIDIA chip](Bumblebee.md#output-wired-to-the-nvidia-chip).

As alternative, you can use [Optimus Manager](https://github.com/Askannz/optimus-manager). You can change between Intel and Nvidia restarting the X server and use external screen use nouveau driver.

### Touchpad

This laptop uses an Elantech touchpad, and as such [libinput](Libinput.md) works well. Two finger scrolling works out of the box (tested on GS63-6RF and GS63-8RE). Install [libinput-gestures](https://aur.archlinux.org/packages/libinput-gestures/) (AUR) for more multitouch actions.

### Networking

#### Wireless

[NetworkManager](NetworkManager.md) works out of the box for Wi-Fi on both 2.4GHz and 5GHz networks.

### Audio

The headphone jack always acts as SPDIF out and subsequently has no volume control and does not mute the speakers when a device is plugged in. [Link to a description of the issue on the ALSA mailing list](https://sourceforge.net/p/alsa/mailman/message/35292536/).

As a workaround it is possible to reassign a microphone input jack using [hdajackretask](Advanced_Linux_Sound_Architecture.md#reconfiguring-inputoutput-ports) to behave as an audio output.

### SteelSeries keyboard

To set color to Steel Series keyboard use [MSIKLM](https://github.com/Gibtnix/MSIKLM)

#### GS63-8RE

Use the instructions on [MSI GS65#Keyboard backlight](MSI_GS65.md#keyboard-backlight) to install [msi-perkeyrgb](https://aur.archlinux.org/packages/msi-perkeyrgb/) (AUR).

### Sleep

If the laptop does not fully enter sleep mode, bluetooth and mobile light stay on and sleep light does not come on. Then try reinstalling [TLP](TLP.md).

### Web camera

#### GS63-8RE

`Fn + F6` will toggle disable/ enable the web camera.

### Power management

#### GS63-8RE

After installing [NVIDIA](NVIDIA.md), [bumblebee](Bumblebee.md), and [bbswitch](Bumblebee.md#power-management) while running [KDE](KDE.md) power usage is down to ~7W or 9 hours according to [powertop](Powertop.md).

## Misc

### BIOS

To access the BIOS, from a cold shutdown, repeatedly press the `delete` key immediately after pressing the power button. To access the Boot Device Menu, from a cold shutdown, repeatedly press the `F11` key immediately after pressing the power button.
