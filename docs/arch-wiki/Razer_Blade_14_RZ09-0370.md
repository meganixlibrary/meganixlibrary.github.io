---
title: "Razer Blade 14 RZ09-0370"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Razer_Blade_14_RZ09-0370"
license: "GFDL-1.3-or-later"
categories: ["Razer"]
revision: 845619
updated: "2025-08-29"
---

# Razer Blade 14 RZ09-0370

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad |  | Yes |
| Keyboard |  | Yes |
| GPU (AMD) | `1002:1638` | Yes |
| GPU (Nvidia) | `10de:249c` | Yes |
| Webcam | `13d3:56d5` | Yes |
| Bluetooth | `8087:0032` | Yes |
| Audio | `1022:15e3` | Partial |
| Wi-Fi | `8086:2725` | Yes |

This page contains information about the Razer Blade 14 RZ09-0370 (mid 2021) the first Razer Blade notebook to have an AMD Ryzen processor. Currently the information on this page corresponds to the RTX 3070 and RTX 3080 QHD 165 Hz display versions, but should apply to other versions.

## Installation

In order to boot into the installation it is important to disable modesetting by adding `nomodeset` to the kernel flags. Disabling only the nouveau modset using `nouveau.modeset=0` can work but is unstable.

You can also opt to install while running the proprietary nvidia drivers.

### EFI system partition

The computer comes with an [EFI system partition](EFI_system_partition.md) from the factory that is used by Windows. The partition is only 100 MiB in size and can cause problems holding both a [boot loader](Arch_boot_process.md#boot-loader) and Arch kernels. Resize this partition, create a new EFI system partition, or reformat the disk before installing.

## Accessibility

The appearance of the BIOS is pretty simple and not very colorful, so it might work well with OCR software.

The BIOS can be navigated via the keyboard. `Left` and `Right` to select the screen, `Up` and `Down` to select an item. `Enter` can be used to enter a menu or change an option. `+` and `-` can be used to change options directly without open a dialog. `F3` can be used to load defaults. `F4` save and exit.

The keyboard layout defaults to QWERTY in the BIOS even if the computer itself has a different keyboard layout. For example with the AZERTY version, keys such as `-` must be accessed using `Shift+)` instead of the regular `-` key.

> **Note:** Blind users should request the help of a sighted person to change BIOS settings.

## Firmware

[fwupd](Fwupd.md) does not support this device.

[Razer statement on the LVFS website](https://fwupd.org/lvfs/search?value=razer): *Updating firmware is only supported on Windows*

### Secure Boot

The BIOS does not seem to support custom keys.

## Battery Life

### nVidia+AMD Hybrid Graphics Battery Drain

If you experience very poor battery life compared to Windows, even after implementing Powertop (which sometimes misidentifies dGPU power use as iwlwifi, bluetooth or webcam power use), TPL and cpupower-gui recommendations, try reverting back to the nvidia525 drivers instead of the nvidia535 drivers; the 535xx series have a known bug which does not properly power down the dGPU even when the iGPU is set to integrated.

### Webcam power drain

The webcam is consuming power regardless of whether it is in use or not as seen in powertop. The recommended methods for disabling the webcam work to disable the webcam but power drain remains constant. Those methods include added blacklist uvcvideo to /etc/modprobe.d/blocklist.conf and echo usb-id > /sys/bus/usb/drivers/unbind.

## Bluetooth

Bluetooth works out of the box, however Bluetooth mice experience lagging and hangs when the laptop is running on battery power and/or under load.

## Audio

The integrated speakers work perfectly. The microphone array works perfectly. The headphone jack produces a muffled (only high frequencies), low volume and apparently mono output. Tested with the 5.12 kernel.

As of Kernel 6.4, the headphone jack still does not work. It produces very low-quality, low-volume unusable sound. Speakers and Bluetooth headsets do work fine, however.

## Backlight

> **Note:** On Linux kernel (5.13) and higher, the backlight seems to change without problem, but one may still need the *systemd* fix. On kernel 6.4+ the backlight and keyboard backlight adjustments works out of the box.

The backlight controls do not work after installation and is caused by [a bug in amdgpu driver](Backlight.md). As suggested in the [OpenSUSE forum](https://bugzilla.opensuse.org/show_bug.cgi?id=1180749), adding the `amdgpu.backlight=0` kernel parameter would solve the issue.

To make [systemd](Systemd.md) save and load brightness settings after restarts, one may need to enable `systemd-backlight@backlight:amdgpu_bl0.service`

## HDMI Port

The external HDMI is bound to the discrete NVIDIA GPU. [Reverse PRIME](PRIME.md#reverse-prime) can be used to allow for using the iGPU for rendering.

## RGB

> **Warning:** OpenRGB is a unofficial software based on reverse engineered protocols, please read the [documentation](https://gitlab.com/CalcProgrammer1/OpenRGB) and the following [warning](https://gitlab.com/CalcProgrammer1/OpenRGB#warning) before using it.

The keyboard RGB lights can be controlled using [openrgb-git](https://aur.archlinux.org/packages/openrgb-git/) (AUR). The logo illumination can be controlled using [logo-control](https://github.com/ychjl/razer_blade_14_2021_rgb_logo_simple_control).
