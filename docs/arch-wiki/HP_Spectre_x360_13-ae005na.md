---
title: "HP Spectre x360 13-ae005na"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/HP_Spectre_x360_13-ae005na"
license: "GFDL-1.3-or-later"
categories: ["HP"]
revision: 833505
updated: "2025-05-08"
---

# HP Spectre x360 13-ae005na

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Video |  | Yes |
| Wireless |  | Yes |
| Bluetooth |  | Yes |
| Audio |  | Partial |
| Touchpad |  | Yes |
| Touchscreen |  | Yes |
| Pen input |  | Yes |
| Webcam |  | Yes |
| Card reader |  | Yes |
| Fingerprint sensor |  | Untested |

This article covers specific configuration of this laptop. Currently based on experience with Gnome, running on Wayland.

## Installation

Disable [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md) in the UEFI (`Esc` to bring up menu, then `F10` for configuration, `F9` for Boot options). Proceed with the [installation guide](https://wiki.archlinux.org/title/Installation_guide).

## Issues and Further Configuration

### Audio

The laptop has a Realtek ALC295 Codec with a 4 speaker system built in. Currently only the 2 speakers on the underside of the machine will work out of the box. The additional speakers can be enabled using [hdajackretask](Advanced_Linux_Sound_Architecture.md#reconfiguring-inputoutput-ports) from the [alsa-tools](https://archlinux.org/packages/?name=alsa-tools) package. To accomplish this, with the Realtek ALC295 codec selected, override pin `0x14` to *Internal Speaker (LFE)* and pin `0x1e` to *Internal Speaker*. The option to show unconnected pins may need to be selected.

More information at <https://bugzilla.kernel.org/show_bug.cgi?id=189331>

### HiDPI

Follow [HiDPI](HiDPI.md) for recommendations here. Gnome works out of the box, but other software may need more configuration.

### Auto Rotation

See [Tablet PC#Automatic rotation](Tablet_PC.md#automatic-rotation) for common methods of achieving this. Installing [iio-sensor-proxy](https://archlinux.org/packages/?name=iio-sensor-proxy) worked with no further configuration needed on Gnome.
