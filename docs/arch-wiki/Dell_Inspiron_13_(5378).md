---
title: "Dell Inspiron 13 (5378)"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Dell_Inspiron_13_(5378)"
license: "GFDL-1.3-or-later"
categories: ["Dell"]
revision: 870134
updated: "2026-03-28"
---

# Dell Inspiron 13 (5378)

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Audio | [8086:9d71](https://linux-hardware.org/?id=pci:8086-9d71-1028-0740) | Yes |
| Bluetooth | [0cf3:e007](https://linux-hardware.org/?id=usb:0cf3-e007) | Yes |
| GPU | [8086:5916](https://linux-hardware.org/?id=pci:8086-5916-1028-0740) | Yes |
| Infrared camera |  | Untested |
| Touchpad | [PS/2](https://linux-hardware.org/?id=ps/2:7e7e-7e7e-dell0740-00-06cb-touchpad) | Yes |
| Touchscreen | [04f3:2494](https://linux-hardware.org/?id=usb:04f3-2494) | Yes |
| Webcam | [0bda:58c2](https://linux-hardware.org/?id=usb:0bda-58c2) | Yes |
| Wi-Fi | [168c:003e](https://linux-hardware.org/?id=pci:168c-003e-1028-0310) | Yes |

## Installation

Nearly everything works out of the box when the [Installation guide](https://wiki.archlinux.org/title/Installation_guide) is followed.

If the laptop cannot boot the Arch Linux [USB flash installation medium](USB_flash_installation_medium.md), then USB boot could be disabled—this can be fixed using the *Enable Boot Support* option under *System Configuration/USB Configuration* in the [#Firmware](Dell_Inspiron_13_(5378).md#firmware).

[Install](Help/Reading.md#installation-of-packages) the [linux-firmware-intel](https://archlinux.org/packages/?name=linux-firmware-intel) and [linux-firmware-atheros](https://archlinux.org/packages/?name=linux-firmware-atheros) [Linux firmware](Linux_firmware.md) packages.

## Graphics

The Intel integrated graphics work well with the `mesa` [OpenGL](OpenGL.md) driver. [Install](Help/Reading.md#installation-of-packages) [mesa](https://archlinux.org/packages/?name=mesa) and, if desired, [mesa-utils](https://archlinux.org/packages/?name=mesa-utils).

The `i915` driver built into the kernel is reliable. The `i915` kernel module should be loaded automatically as long as `nomodeset` is not set as a [kernel parameter](Kernel_parameters.md)—see [Intel graphics#Loading](Intel_graphics.md#loading).

> **Note:** The Intel Vulkan drivers may cause issues with display managers such as [lightdm](https://archlinux.org/packages/?name=lightdm) or [sddm](https://archlinux.org/packages/?name=sddm) if these are running in X: sometimes the machine will boot to a black screen with magenta stripes. These issues can be fixed by reverting to the `i915` driver.

## Touchscreen

The touchscreen works out of the box—see [Tablet PC](Tablet_PC.md) and [Touchscreen](Touchscreen.md) for information on getting the most from your touchscreen.

> **Tip:** If you use [Firefox](Firefox.md), you may want to enable touchscreen scrolling, zooming, and long-press gestures—see [Firefox/Tweaks#Enable touchscreen gestures](Firefox/Tweaks.md#enable-touchscreen-gestures).

## Infrared camera

The [Realtek infrared camera](https://web.archive.org/web/20241001060651/https://www.dell.com/support/kbdoc/en-us/000141095/windows-10-hello-facial-recognition-feature-supported-systems-and-requirements) is optional, and is not present in all Inspiron 13 (5378) models. It can be used for facial recognition software such as [howdy](https://aur.archlinux.org/packages/howdy/) (AUR).

Howdy [has been tested and works](https://github.com/boltgolt/howdy/wiki/Cameras-that-have-been-verified-to-work-with-Howdy) on the Dell Inspiron 5379, which has the [same IR camera model](https://www.dell.com/support/home/en-us/drivers/driversdetails?driverid=twvgh) as the 5378.

## Accessibility

See [Laptop/Dell#Accessibility](Laptop/Dell.md#accessibility).

The boot menu is simple text (not graphical) against a black background.

See the [#Firmware](Dell_Inspiron_13_(5378).md#firmware) section below for instructions to access the firmware.

## Firmware

UEFI firmware and other device firmware is available through the [Linux Vendor Firmware Service (LVFS)](https://fwupd.org/), and can be installed using [fwupd](https://archlinux.org/packages/?name=fwupd).

The boot menu can be accessed by pressing (spamming) `F12` at boot, when the Dell logo first appears. This will bring up a text-only boot menu which will contains two headings (unless legacy/BIOS boot devices are available): *UEFI Boot* and *Other Options*. No keys need to be pressed to switch between headings. The *BIOS Setup* entry at the bottom. Cursor to this using the arrow keys and hit `Enter` to select it.

The firmware can be accessed directly by pressing (spamming) `F2` at boot, when the Dell logo first appears. A message, *Entering Setup*, should appear when the system acknowledges the `F2` keypress.

> **Note:** The [Fn](https://en.wikipedia.org/wiki/Fn_key) lock is on by default. The keystroke is `Fn+F2` instead of `F2` if Fn lock is enabled. See [#Function keys](Dell_Inspiron_13_(5378).md#function-keys).

## Function keys

| Key | Visible? | Marked? | Effect |
|---|---|---|---|
| Fn+Esc | No | Yes | Toggles Fn lock |
| Fn+F1 | Yes | Yes | `XF86AudioMute` |
| Fn+F2 | Yes | Yes | `XF86AudioLowerVolume` |
| Fn+F3 | Yes | Yes | `XF86AudioRaiseVolume` |
| Fn+F4 | Yes | Yes | `XF86AudioPrev` |
| Fn+F5 | Yes | Yes | `XF86AudioPlay` |
| Fn+F6 | Yes | Yes | `XF86AudioNext` |
| Fn+F7 | No | No | None |
| Fn+F8 | Yes | Yes | Presses Super+P |
| Fn+F9 | Yes | Yes | `XF86Search` |
| Fn+F10 | No | Yes | Toggles keyboard backlight |
| Fn+F11 | Yes | Yes | `XF86MonBrightnessDown` |
| Fn+F12 | Yes | Yes | `XF86MonBrightnessUp` |
| Fn+PrtScr | Yes | Yes | `XF86RFKill` |
| Fn+Up | No | Yes | PgUp |
| Fn+Down | No | Yes | PgDn |
| Fn+Left | No | Yes | Home |
| Fn+Right | No | Yes | End |
| Fn+Ctrl (Right) | No | Yes | Menu |

## Fan control

The default fan settings allow the CPU to reach 70-85 °C before the fan speeds up. To make the laptop to run cooler, use [i8kutils](https://aur.archlinux.org/packages/i8kutils/) (AUR) to manually set the fan start temperature. The BIOS seems to override fan control by default, so [install](Help/Reading.md#installation-of-packages) [dell-bios-fan-control-git](https://aur.archlinux.org/packages/dell-bios-fan-control-git/) (AUR) to give control of the fan to the OS. Note that manually setting the fan profile has a drawback of not letting the fan reach full speed (6000 RPM BIOS control, 5000 RPM manual) since Dell did not publish documentation for the fan.

This model only has one fan, and it is identified as the right fan. Setting the left fan speed has no effect. A working fan profile using [dell-bios-fan-control-git](https://aur.archlinux.org/packages/dell-bios-fan-control-git/) (AUR) will look something like this:

```
set config(0)   {{- 0}  -1  50  -1  50}
set config(1)   {{- 1}  45  65  45  65}
set config(2)   {{- 2}  60  75  60  75}
set config(3)   {{- 2}  70 128  70 128}
```

See [Fan speed control#Dell laptops](Fan_speed_control.md#dell-laptops) for more information.
