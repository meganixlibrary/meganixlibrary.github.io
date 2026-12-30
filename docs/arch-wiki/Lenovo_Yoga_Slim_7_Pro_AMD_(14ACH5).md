---
title: "Lenovo Yoga Slim 7 Pro AMD (14ACH5)"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_Yoga_Slim_7_Pro_AMD_(14ACH5)"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 865314
updated: "2026-02-13"
---

# Lenovo Yoga Slim 7 Pro AMD (14ACH5)

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad | PS/2 | Yes |
| Keyboard |  | Yes |
| GPU | `1002:1638` | Yes |
| Webcam | `13d3:5419` | Yes |
| Bluetooth | `0489:e0cd` | Yes |
| Audio | `1022:15e3` | Yes |
| Wi-Fi | `14c3:7961` | Yes |
| TPM |  | Untested |

This laptop comes in an O or D model:

O = Onboard Vega graphics

D = Onboard + Dedicated nVidia MX450 2GB GPU

## Installation

In order to install, [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md) must be disabled in the UEFI. You can enter it by pressing `F2` (or `Fn+F2`) during boot. In order to access the boot-menu allowing you to choose a non standard boot device (like USB devices), press `F12` (or `Fn+F12`) during boot.

## Firmware

While Lenovo is known to support [fwupd](Fwupd.md) in general, the Yoga Slim 7 has not been added yet.

### UEFI

The UEFI can be accessed at boot by pressing `F2`, minimal options are available.

Updates are currently provided by Lenovo as Windows binaries.

## Display

The laptop comes with an optional 2800x1800 90hz glossy display: recommended settings for Gnome are 200% scale and 85% font scale, KDE scaling is customizable enough to handle the resolution.

For more details, see [HiDPI](HiDPI.md).

## Graphics

The integrated Vega graphics are decent, on the D model the dedicated NVIDIA graphics can be disabled in the BIOS under the "UMA Graphics" setting.

When using the dedicated NVIDIA graphics it is recommended to keep the chip off when not in use using one of the [NVIDIA Optimus](NVIDIA_Optimus.md) solutions

## Power management

### Suspend

s0ix is the only supported sleep mode, this mode works well in kernel 5.16 onwards although a slight drain is observed while the machine is in a sleep state.

### Hibernation

Untested although hibernation should work using kernels 5.16 onwards.

### Battery Saving

Using GNOME, the battery saving profile can be changed which is reflected in the UEFI

- Battery Life − Battery Saver
- Balanced − Intelligent Cooling
- High Performance − Performance

It is recommended to install [TLP](TLP.md) for battery saving.

A custom resolution of 2880x1800 at 60hz can be added to reduce drain from running the display at 90hz.

> **Note:**
> - When operating in Balanced power mode on AC power, the machines fan will often be spinning.
> - Battery conservation mode and Rapid Charge mode can be turned on from Windows using Lenovo Vantage program. It will stay turned on after booting Linux. They can also be controlled on Gnome via the [IdeaPad Controls extension](https://extensions.gnome.org/extension/8007/ideapad-controls/)
