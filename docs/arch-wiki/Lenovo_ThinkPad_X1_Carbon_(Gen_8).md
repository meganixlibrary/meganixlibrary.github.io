---
title: "Lenovo ThinkPad X1 Carbon (Gen 8)"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_ThinkPad_X1_Carbon_(Gen_8)"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 831131
updated: "2025-04-05"
---

# Lenovo ThinkPad X1 Carbon (Gen 8)

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Video |  | Yes |
| Wireless |  | Yes |
| Ethernet |  | Yes |
| Mobile broadband |  | Yes |
| Audio |  | Yes |
| TouchPad |  | Yes |
| TrackPoint |  | Yes |
| Webcam |  | Yes |
| Fingerprint reader |  | Yes |
| Bluetooth |  | Yes |
| NFC |  | No |

## Firmware

[In August of 2018 Lenovo has joined](https://blogs.gnome.org/hughsie/2018/08/06/please-welcome-lenovo-to-the-lvfs/) the [Linux Vendor Firmware Service (LVFS)](https://fwupd.org/) project, which enables firmware updates from within the OS. BIOS updates (and possibly other firmware such as the Thunderbolt controller) can be queried for and installed through [fwupd](Fwupd.md).

Lenovo may in the future provide cabinet files that can be directly installed with fwupdmgr. Check for Linux *.cab* files from the [Lenovo ThinkPad X1 Carbon (Gen 8) driver website](https://pcsupport.lenovo.com/de/de/products/laptops-and-netbooks/thinkpad-x-series-laptops/thinkpad-x1-carbon-8th-gen-type-20u9-20ua/20u9/parts/display/compatible).

## Power management

The BIOS has two *Sleep State* options, Windows and Linux, which you can find in at *Config > Power > Sleep State*. The Linux option is the traditional S3 power state where all hardware components are turned off except for the RAM, and it should work normally. The Windows option is a newer software-based "modern standby" which works on Linux (despite the name). One possible benefit to the Windows sleep state is faster wake up time, and one possible drawback is increased power usage.

## Audio

See [Lenovo ThinkPad X1 Carbon (Gen 7)#Audio](Lenovo_ThinkPad_X1_Carbon_(Gen_7).md#audio).

## Brightness control

See [acpid#Enabling backlight control](Acpid.md#enabling-backlight-control) if the LCD brightness keys do not work by default.

## NFC

Lenovo developers do not think NFC is a priority as of [August 2020](https://forums.lenovo.com/t5/_/X1-Carbon-Gen8-coming-with-Fedora-Linux/m-p/5011378#5042158).

## See also

- [Product Specifications Reference (PSREF)](https://psref.lenovo.com/syspool/Sys/PDF/ThinkPad/ThinkPad_X1_Carbon_Gen_8/ThinkPad_X1_Carbon_Gen_8_Spec.pdf)
- [Hardware maintenance manual](https://download.lenovo.com/pccbbs/mobiles_pdf/x1_yoga_gen5_x1_carbon_gen8_hmm_en.pdf)
- [User guide](https://download.lenovo.com/pccbbs/mobiles_pdf/x1_yoga_g5_x1_carbon_g8_ug_en.pdf)
- <https://ubuntu.com/certified/202005-27937>
