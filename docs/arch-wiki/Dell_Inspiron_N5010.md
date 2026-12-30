---
title: "Dell Inspiron N5010"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Dell_Inspiron_N5010"
license: "GFDL-1.3-or-later"
categories: ["Dell"]
revision: 845572
updated: "2025-08-29"
---

# Dell Inspiron N5010

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad | `413c:8162` | Yes |
| Keyboard | `413c:8161` | Yes |
| Webcam | `0c45:6480` | Yes |
| Ethernet | `10ec:8136` | Yes |
| Bluetooth | `0a5c:4500` | Yes |
| SD-card reader |  | Yes |
| Audio | `8086:3b56` | Yes |
| Wi-Fi | `8086:0083` | Yes |

## Accessibility

The appearance of the BIOS is pretty simple and not very colorful, so it might work well with OCR software. It does not provide mouse support.

> **Note:** Blind users should request the help of a sighted person to change BIOS settings.

Selecting the boot medium and changing settings may be accessed by pressing `F12` during POST.

This device has beep codes but no corresponding LED.

## Firmware

[fwupd](Fwupd.md) does not support this device yet.

### UEFI

This laptop does not support UEFI at all. Use a [BIOS boot loader](Arch_boot_process.md#boot-loader) instead.

## Bluetooth

Both pairing, sending files and receiving files works out of the box, tested with *blueman*.

If the Bluetooth interface is not detected, try to install [bluez-hid2hci](https://archlinux.org/packages/?name=bluez-hid2hci), as suggested [on the forums](https://bbs.archlinux.org/viewtopic.php?id=177679).

## See also

- Setup guide: <https://downloads.dell.com/manuals/all-products/esuprt_laptop/esuprt_inspiron_laptop/inspiron-15-intel-n5010_setup%20guide_en-us.pdf>
- Official service manual: <https://dl.dell.com/manuals/all-products/esuprt_laptop/esuprt_inspiron_laptop/inspiron-15-intel-n5010_service%20manual_en-us.pdf>
