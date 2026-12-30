---
title: "CUPS/Printer-specific problems: Xerox or FujiXerox"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/CUPS/Printer-specific_problems#Xerox_or_FujiXerox"
license: "GFDL-1.3-or-later"
categories: ["Printers"]
revision: 886201
updated: "2026-09-25"
part_of: "CUPS/Printer-specific_problems.md"
---

# CUPS/Printer-specific problems: Xerox or FujiXerox

| Printer | Driver/filter | Notes |
|---|---|---|
| DocuPrint 203A | [hplip](https://archlinux.org/packages/?name=hplip) | Using the **DocuPrint P8e(hpijs)** driver, or the Brother driver on FujiXerox's website (see [#Brother](brother.md) for more information on how to install custom Brother drivers). |
| Phaser 3020 | [xerox-phaser-3020](https://aur.archlinux.org/packages/xerox-phaser-3020/) (AUR) | Also supports Phaser 3052, 3117, 3140, 3155, 3160, 3200MFP, 3250, 3260, 3300MFP, 3320, 3435, 3600, 6110MFP, WorkCentre 3025, 3210, 3215, 3220, 3225, 3315, 3325, 3550, 4118, PE120, PE220, FaxCentre 2218. |
| Phaser 3100MFP | Install Xerox's driver | See [#Phaser 3100MFP](xerox-or-fujixerox.md#phaser-3100mfp) for more instructions. |
| Phaser 6115MFP | [foomatic](../../CUPS.md#foomatic) |  |
| Phaser 6121MFP | [foomatic](../../CUPS.md#foomatic) |  |
| Xerox Workcentre 3119 | [splix](https://aur.archlinux.org/packages/splix/) (AUR) | Since Samsung SCX-4200 is the rebranded Xerox 3119, splix package works for both |
| Phaser 6510 | [xerox-workcentre-6515-6510](https://aur.archlinux.org/packages/xerox-workcentre-6515-6510/) (AUR) | Double-sided duplex unit requires a workaround in CUPS printer configuration |
| WorkCentre 6015 | [xerox-workcentre-6015](https://aur.archlinux.org/packages/xerox-workcentre-6015/) (AUR) | PPD for Workcentre 6015B/6015N/6015NI in english and french |
| **Printer** | **Driver/filter** | **Notes** |

## Custom drivers

### Phaser 3100MFP

Once you have downloaded the drivers, execute the driver installer and accept the licence:

```
# cd printer
# ./XeroxPhaser3100.install
```

Note that the driver is 32 bit, so some 32 bit libraries will be required on an x86_64 system: [lib32-libpng12](https://aur.archlinux.org/packages/lib32-libpng12/) (AUR), [lib32-zlib](https://archlinux.org/packages/?name=lib32-zlib), [lib32-libjpeg6-turbo](https://aur.archlinux.org/packages/lib32-libjpeg6-turbo/) (AUR), [lib32-libcups](https://archlinux.org/packages/?name=lib32-libcups), [lib32-libxext](https://archlinux.org/packages/?name=lib32-libxext), [lib32-libx11](https://archlinux.org/packages/?name=lib32-libx11), [lib32-gcc-libs](https://archlinux.org/packages/?name=lib32-gcc-libs), [lib32-libstdc++5](https://aur.archlinux.org/packages/lib32-libstdc%2B%2B5/) (AUR)

For the scanner, create an `/etc/sane.d` directory if it does not already exist, because it is needed by the installer:

```
# mkdir -p /etc/sane.d
```

Now install the driver:

```
# cd scanner/
# ./XeroxPhaser3100sc.install
```

Again, on an x86_64 install, 32 bit libraries will be needed.

### Phaser 6125N

FujiXerox does not support Linux on this model. A slightly adapted [custom driver](https://rickvanderzwet.nl/trac/personal/wiki/XeroxPhaser6125N) has been found to work out of the box.

To install the tarball, run:

```
# tar -C / --keep-newer-files -xvzf cups-xerox-phaser-6125n-1.0.0.tar.gz
```

### Phaser 6510

This Xerox printer should work with IPP Everywhere.

The PPD file is still available in the AUR if needed. Double-sided duplex printing in the PPD file must be enabled with a special flag `-o XRXOptionDuplex=True` passed to `lpadmin`.
