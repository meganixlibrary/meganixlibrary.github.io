---
title: "Lenovo Yoga Slim 7i Aura (15ILL9)"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_Yoga_Slim_7i_Aura_(15ILL9)"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 870203
updated: "2026-03-29"
---

# Lenovo Yoga Slim 7i Aura (15ILL9)

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Keyboard |  | Yes |
| Touchpad | `04F3:06FA` | Yes |
| Touchscreen | `4858:3132` | Yes |
| GPU | `8086:9a49` | Yes |
| Audio | `8086:a828` | Yes |
| Webcam | `30c9:00CA` | Yes |
| Wi-Fi | `8086:A840` | Yes |
| Bluetooth | `8087:0037` | Yes |
| TPM |  | Yes |
| Fan(s) |  | Yes |

Most functionality works out of the box with [kernel](Kernel.md) 6.19.6 and UEFI (also misnamed BIOS) version NYCN69WW. Users with previous UEFI versions should upgrade to NYCN67WW or later, as it has been reported that earlier versions prevented Linux from running properly on this laptop.

Everything works as expected, with the following exceptions:

## Suspend

The system only supports `s2idle` sleep mode (as shown by `cat /sys/power/mem_sleep`)

## Firmware

[fwupd](Fwupd.md) does not support BIOS updates for this model. BIOS updates are only provided by Lenovo as Windows *.exe* files.

A workaround is to execute the installer from a [custom Windows PE image](Windows_PE.md#custom-windows-pe-images).
