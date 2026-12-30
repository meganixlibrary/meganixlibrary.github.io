---
title: "Lenovo S20-30"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_S20-30"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 886587
updated: "2026-10-01"
---

# Lenovo S20-30

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad |  | Yes |
| Keyboard |  | Yes |
| GPU | `8086:0f31` | Yes |
| Webcam |  | Yes |
| Ethernet | `10ec:8136` | Yes |
| Bluetooth | `105b:e065` | Yes |
| SD-card reader | `0bda:0129` | Yes |
| Audio | `8086:0f04` | Yes |
| Wi-Fi | `14e4:4365` | Yes |

This is one of the products from the [Lenovo S-series](https://shop.lenovo.com/de/de/laptops/lenovo/s-series), which is different from the IdeaPad S-Series.

## BIOS

The BIOS and the boot menu can be accessed by using the *alternative* power button, which is a small circular one on the left side near by the main power button.

## Wi-Fi

Works after installing the proprietary [broadcom-wl](Broadcom_wireless.md#broadcom-wl) driver, which supports Broadcom BCM43142.

## Graphics

See [Intel graphics](Intel_graphics.md) and [xrandr](Xrandr.md).

## Backlight

Use one of the [backlight utilities](Backlight.md#backlight-utilities) (tested with [light](https://aur.archlinux.org/packages/light/) (AUR)) to adjust the backlight and control it with keyboard shortcuts [by the method of your choice](Keyboard_shortcuts.md#xorg).

With kernel 4.0.x backlight can still be changed, but the keys for increasing or decreasing backlight brightness do not work anymore.

## Audio

Install [alsa-utils](https://archlinux.org/packages/?name=alsa-utils). See [ALSA](Advanced_Linux_Sound_Architecture.md) for detailed information. To turn on the internal microphone, start `alsamixer` and increase the volume.

## SD Card Reader

This requires the `rtsx_usb` module [\[1\]](https://cateee.net/lkddb/web-lkddb/MFD_RTSX_USB.html). [Load the module](Kernel_module.md) and [blacklist](Kernel_module.md#blacklisting) `sdhci`, `sdhci_acpi` and `sdhci_pci`, or install [lenovo-s20-30](https://aur.archlinux.org/packages/lenovo-s20-30/) (AUR), then [regenerate the initramfs](Mkinitcpio.md#image-creation-and-activation).

## Changing fan mode

The fan mode can be changed with `echo 'X'>/sys/bus/platform/drivers/ideapad_acpi/VPC2004:00/fan_mode` provided by the ideapad-laptop kernel module, where X defines the fan cooling mode, i.e X can be one of the following possibilities:

- 1 = interval cooling
- 2 = regulate fan speed depending on temperature (default, but shows 133 or 5 by inspecting with `cat`)

In fan cooling mode 2, the fan starts, if the CPU temperature reaches 35°C and stops after the temperature is lower than 31°C.
