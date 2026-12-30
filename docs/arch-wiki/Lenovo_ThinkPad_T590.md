---
title: "Lenovo ThinkPad T590"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_ThinkPad_T590"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 871623
updated: "2026-04-18"
---

# Lenovo ThinkPad T590

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU (Intel) | `8086:3ea0` | Yes |
| GPU (NVIDIA) | `10de:1d13` | Untested |
| Ethernet | `8086:15be` | Yes |
| Wi-Fi | `8086:9df0` | Yes |
| Audio | `8086:9dc8` | Yes |
| Touchpad | PS/2 | Yes |
| Webcam | `04f2:b604` | Yes |
| Bluetooth | `8087:0aaa` | Yes |
| Mobile broadband |  | No |
| Fingerprint Sensor | `06cb:00bd` | Untested |

For a general overview of laptop-related articles and recommendations, see [Laptop](Laptop.md).

## TrackPoint and Touchpad

See [Lenovo ThinkPad T490#Touchpad](Lenovo_ThinkPad_T490.md#touchpad).

## Power management/Throttling issues

It is unclear if this model is affected or if current firmware has addressed the issue.

See

- X1 Carbon Gen 6 [Power management/Throttling issues](Lenovo_ThinkPad_X1_Carbon_(Gen_6).md#power-managementthrottling)
- ThinkPad T480s [Thermal Throttling Fix](Lenovo_ThinkPad_T480s.md#thermal-throttling)
- <https://github.com/erpalma/throttled>

## Firmware

Lenovo provides firmware updates for this device through the *Linux Vendor Firmware Service* (LVFS).

Available updates and changelogs can be found on the [LVFS website](https://fwupd.org/lvfs/search?value=Thinkpad+T590). These include security patches for the Intel Management Engine and the system firmware.

The updates can be installed using [fwupd](Fwupd.md).

## Mobile broadband

No working Linux driver for Fibocom L850-GL. See [this thread](https://forums.lenovo.com/t5/Linux-Discussion/X1C-gen-6-Fibocom-L850-GL-Ubuntu-18-04/m-p/4078413) and [this thread](https://forums.lenovo.com/t5/Linux-Discussion/Linux-support-for-WWAN-LTE-L850-GL-on-T580-T480/td-p/4067969) for more info.
