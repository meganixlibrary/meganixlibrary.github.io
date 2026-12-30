---
title: "HP ProBook 440 G4"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/HP_ProBook_440_G4"
license: "GFDL-1.3-or-later"
categories: ["HP"]
revision: 845595
updated: "2025-08-29"
---

# HP ProBook 440 G4

| Device | PCI/USB ID | Working? |
|---|---|---|
| GPU | `8086:5916` | Yes |
| Audio | `8086:9d71` | Yes |
| Ethernet | `10ec:8168` | Yes |
| Wi-Fi | `8086:095a` | Yes |
| Bluetooth | `8087:0a2a` | Yes |
| Touchpad | PS/2 | Yes |
| Card reader | `10ec:522a` | Yes |
| Webcam | `04f2:b595` | Yes |
| Fingerprint Reader | `138a:003f` | Not tested |

## Device information

Basic information for the new [HP ProBook 440 G4](https://www.notebookcheck.net/HP-updates-the-mainstream-ProBook-400-series.174476.0.html) model. Hardware works out of the box. No configuration was needed. Information for the "Not tested" units will be posted additionally.

## Firmware

HP does not provide update files for Linux. Download a file for Windows. To update just follow instructions from your BIOS.

- Download update for your model (e.g. sp79822.exe)
- Format USB driver as FAT32
- Create on this USB driver folder `Hewlett-Packard\BIOS\New`
- Extract downloaded file (e.g. sp79822.exe) with 7z

```
$ 7z e sp79822.exe
```

- Copy extracted files to the created folder `Hewlett-Packard\BIOS\New` (also the archive sp79822.exe)
- Reboot the system and enter BIOS
- Run BIOS update and follow instructinos
