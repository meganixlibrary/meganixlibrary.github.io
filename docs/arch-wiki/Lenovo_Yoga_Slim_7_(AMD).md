---
title: "Lenovo Yoga Slim 7 (AMD)"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_Yoga_Slim_7_(AMD)"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 885596
updated: "2026-09-13"
---

# Lenovo Yoga Slim 7 (AMD)

> **This article or section is a candidate for merging with [Laptop/Lenovo#Yoga_series](Laptop/Lenovo/lenovo.md#yoga-series).** **Notes:** Outdated information, does not need its own page. (Discuss in [Talk:Lenovo Yoga Slim 7 (AMD)](https://wiki.archlinux.org/title/Talk:Lenovo_Yoga_Slim_7_%28AMD%29))

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad |  | Yes |
| Keyboard |  | Yes |
| Video |  | Partial |
| Webcam |  | Yes |
| Bluetooth |  | Yes |
| Audio |  | Yes |
| Wireless |  | Yes |
| TPM |  | Untested |

## Installation

In order to install, [secure boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md) must be disabled in the BIOS. You can enter it by pressing `F2` (or `Fn+F2`) during bootup. In order to access the boot-menu allowing you to choose a non standard boot device (like USB devices), press `F12` (or `Fn+F12`) during bootup.

Initially, the touchpad is unusable, see Touchpad section below.

## Touchpad

The touchpad does not work to begin with. It may work initially with [libinput](Libinput.md) or [synaptics](Touchpad_Synaptics.md), but only sometimes. The touchpad can be seen registered either as `Elan Touchpad` or `ELAN0634:00 04F3:3124` in the [Xorg](Xorg.md) logs. Since the touchpad only works, when it is seen registered as `ELAN0634:00 04F3:3124` in the [Xorg](Xorg.md) logs, the touchpad works quite randomly, but not consistently. To circumvent this, one has to [blacklist](Kernel_module.md#blacklisting) the `elan_i2c` kernel module.

`elants_i2c` would need to be blacklisted instead for the Intel version of the Lenovo Yoga Slim 7.

## Firmware

While Lenovo is known to support [fwupd](Fwupd.md) in general, the Yoga Slim 7 has not been added yet.

### UEFI

"BIOS updates" are currently provided by Lenovo as a Windows binary that can only be executed on the original Windows installation.

## Suspend

See [Power management/Suspend and hibernate#Changing suspend method](Power_management/Suspend_and_hibernate.md#changing-suspend-method).

## Hibernation

The Yoga Slim 7 14ARE05 model does not resume from sleep and needs to be forcefully shut down by holding the power button for 10 seconds after opening the lid. This can be resolved by enabling the advanced settings in the BIOS using the [Yoga BIOS unlock](https://github.com/esno/yoga-bios-unlock) tool, and then changing the option *AMD PBS > S3/Modern Standby Support* to *S3 Enable* in the BIOS.

As of kernel 5.16.15, suspend and hibernate work.

## Backlight

If backlight control does not work, pass `acpi_backlight=video` and `amdgpu.backlight=0` as [kernel parameters](Kernel_parameters.md).
