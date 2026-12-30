---
title: "Dell Latitude 3520"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Dell_Latitude_3520"
license: "GFDL-1.3-or-later"
categories: ["Dell"]
revision: 830948
updated: "2025-04-05"
---

# Dell Latitude 3520

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad |  | Yes |
| Keyboard |  | Yes |
| GPU |  | Yes |
| Webcam | `0c45:6d1a` | Yes |
| Ethernet |  | Yes |
| Bluetooth | `8087:0026` | Yes |
| SD-card reader |  | Yes |
| Audio |  | Yes |
| Wireless |  | Yes |
| Fingerprint reader | `27c6:639c` | Yes |
| TPM |  | Untested |

## Installation

Disable [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md) to boot the live USB. Most drivers work out of the box in the Arch Linux Installation medium.

## Accessibility

The appearance of the BIOS is pretty simple and not very colorful, so it might work well with OCR software. However, it requires the user to use a mouse.

> **Note:** Blind users should request the help of a sighted person to change BIOS settings.

This device has a diagnostic LED which may visualize beep codes in some cases. See the "Diagnostic LED" section in [the service manual](Dell_Latitude_3520.md#see-also) for more details. The service manual also contains shortcuts which are needed to trigger certain features, such as the boot menu and settings (`F12`).

## Firmware

Dell website provides firmware updates for Docks which can be installed using [fwupd](Fwupd.md), although this has not been tested yet. [\[1\]](https://www.dell.com/support/home/en-us/product-support/product/latitude-15-3520-laptop/drivers)

## Bluetooth

Bluetooth works out of the box.

After suspending, Bluetooth may stop working. [Restart](Help/Reading.md#control-of-systemd-units) `bluetooth.service` to fix it.

## See also

- Setup and specifications guide: <https://dl.dell.com/topicspdf/latitude-15-3520-laptop_owners-manual_en-us.pdf>
- Official service manual: <https://dl.dell.com/topicspdf/latitude-15-3520-laptop_owners-manual3_en-us.pdf>
