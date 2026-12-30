---
title: "Toshiba Satellite L300"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Toshiba_Satellite_L300"
license: "GFDL-1.3-or-later"
categories: ["Toshiba"]
revision: 868576
updated: "2026-03-09"
---

# Toshiba Satellite L300

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad |  | Yes |
| Keyboard |  | Yes |
| GPU | `8086:2a02` | Yes |
| Webcam | `04f2:b070` | Yes |
| Ethernet | `10ec:8136` | Yes |
| SD-card reader |  | Yes |
| Audio | `8086:284b` | Yes |
| Wi-Fi | `168c:002a` | Yes |
| PCMCIA |  | Untested |
| Modem |  | Untested |

This document applies to the entire L300 series, in particular the L300-OG1 and L300-12K.

If your laptop is eligible to a BIOS update and has a version lower than v2.20 you probably have fan control problems and the `Fn` key and PC speaker might not work. See below for a method to upgrade your BIOS.

## Accessibility

The appearance of the BIOS is pretty simple (blue or dark grey on a light grey background), so it might work well with OCR software. It is fully keyboard driven.

The BIOS is accessed with the `F2` key, while `F12` opens the boot device selection menu.

## Firmware

This device uses a BIOS, it will not be supported by [fwupd](Fwupd.md) and does not provide [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md).

### BIOS upgrade

Most of the L300 and L305 series laptops come with the InsydeH2O BIOS version 1.50. This BIOS might results in a dead `Fn` key and an improperly controlled fan depending on the exact laptop model (i.e the L300-OG1 needs the BIOS update from 1.50 to 2.20, but on the L300-12K everything is working on version 1.50). Get the fan working properly especially if you wish to use suspend and/or hibernate. The dead `Fn` key problem however is not a show stopper. The upgraded BIOS will also mean the PC speaker will start working. Ensure you get the correct file for your specific model: for example, the latest BIOS version (v2.20 since 2010) for the L300-OG1 is available from [Dynabook Canada](https://support.dynabook.com/support/driversOSResults?freeText=1200012327). Other models can be found starting at [Dynabook global website](https://dynabook.com/global/en/index.html), selecting the region it was sold in, going to the support section for discontinued products and entering either the serial number or choosing from the family/series/model drop-down menus.

This file is a Windows-only executable - it does not contain anything usable under DOS. Nor can this BIOS be flashed using the Linux [flashrom](https://archlinux.org/packages/?name=flashrom) application. There are only two ways to flash the ROM with that file:

- Run the file as an executable under a Microsoft Windows environment or,
- Use the undocumented "brick" repair method (below) proposed by Toshiba.

As the first method is straightforward it will not be discussed here. Below is the alternate method outlined for Linux-only users:

> **Warning:** Do this at your own risk - if done improperly you may permanently "brick" your laptop. Read the [Windows PE](Windows_PE.md) page to create an external medium with a Microsoft Windows environment suitable for the supported BIOS update procedure.

1. The `.exe` file is a [7zip](https://archlinux.org/packages/?name=7zip) compressed file. Use the command `7z e filename.exe` to extract.
2. The only important file is the `.fd` file. Rename that file to `BIOS.fd`.
3. Copy the `BIOS.fd` file onto the root directory of a USB flash drive.
4. Remove any inserted CD, the power cord, the battery, and the hard drive from your laptop.
5. Insert the USB flash drive into a USB port on your laptop.
6. Simultaneously hold down the `Fn` and `F` keys.
7. Plug in the power cord to the laptop while still holding `Fn+F`.
8. Press the "Power On" button of laptop while still holding `Fn+F`.
9. The USB flash drive light should start to flash. You may now release the `Fn+F` keys after a few seconds.
10. Leave the laptop for about 1 minute. The ROM is being flashed. Your laptop will eventually turn itself off and it may reboot.
11. You may turn off laptop now if it has rebooted successfully. If it just turned itself off then continue...
12. Unplug the power cord, remove the USB flash drive, replace the laptop hard drive and battery. Re-plug power cord.
13. Reboot laptop and enter the BIOS setup using `F2`. You should see that it has successfully upgraded your BIOS.

## Function keys

| Key | Visible?¹ | Marked?² | Effect |
|---|---|---|---|
| `Fn+Esc` | Yes | Yes | `XF86AudioMute` |
| `Fn+F1` | Yes | Yes | `XF86ScreenSaver` |
| `Fn+F2` | Yes | Yes | `XF86Battery` |
| `Fn+F3` | Yes | Yes | `XF86Sleep`³ |
| `Fn+F4` | Yes | Yes | `XF86Suspend`³ |
| `Fn+F5` | Yes | Yes | `XF86Display` |
| `Fn+F6` | Yes | Yes | `XF86MonBrightnessDown` |
| `Fn+F7` | Yes | Yes | `XF86MonBrightnessUp` |
| `Fn+F8` | Yes | Yes | `XF86WLAN` |
| `Fn+F9` | No | Yes | See [Touchpad Synaptics#Software toggle](Touchpad_Synaptics.md#software-toggle) |
| `Fn+F10` | See ⁴ | Yes | `XF86Num_Lock`⁴ |
| `Fn+F11` | See ⁴ | Yes | `XF86Num_Lock`⁴ |
| `Fn+F12` | Yes | Yes | `XF86Scroll_Lock` |
| `Fn+1` | No | Yes | Marking looks like `XF86ZoomOut`, untested outside of twm. |
| `Fn+2` | No | Yes | Marking looks like `XF86ZoomIn`, untested outside of twm. |

1. The key is visible to `xev` and similar tools
2. The physical key has a symbol on it, which describes its function
3. systemd-logind handles this by default
4. Before sending `XF86Num_Lock`, toggles between secondary functions: either the numeric pad (`9` to `0`, `/`, `*`, `-`, `+`) or navigation keys (`Home`, `Up`, `PageUp`, `Left`, `Right`, `End`, `Down`, `PageDown`, `Ins` and `Del`) while lighting up the corresponding LED on the keyboard.
