---
title: "ASUS Zenbook UX305"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/ASUS_Zenbook_UX305"
license: "GFDL-1.3-or-later"
categories: ["ASUS"]
revision: 868385
updated: "2026-03-08"
---

# ASUS Zenbook UX305

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| [GPU](Intel_graphics.md) | `8086:161e` | Yes |
| [Wi-Fi](Network_configuration/Wireless.md) | `8086:095a` | Yes |
| [Audio](Advanced_Linux_Sound_Architecture.md) | `8086:160c` | Yes |
| [Touchpad](Laptop.md#touchpad) | PS/2 | Yes |
| Webcam | `064e:9700` | Yes |
| [Bluetooth](Bluetooth.md) | `8087:0a2a` | Yes |
| SD card reader |  | Yes |

This page contains instructions, tips, pointers, and links for installing and configuring Arch Linux on the [ASUS Zenbook UX305](https://www.asus.com/Notebooks/ASUS-ZenBook-UX305FA/specifications/).

Hardware reference from UX305-FB041H. Model available since **12 feb 2015**.

## Hardware lists

See [\[1\]](https://gist.github.com/anonymous/6363a5462af10ee18c0c) for specific hardware information.

See [\[2\]](https://gist.github.com/precurse/6dc1990cd000551c8f11) for UX305CA (Skylake) hardware information. Physically labelled with UX305C on laptop, but UX305CA shows in [dmesg](Core_utilities.md#essentials). See and contribute to discussion tab of this page for fixes.

## Touchpad

Works after installing [xf86-input-libinput](https://archlinux.org/packages/?name=xf86-input-libinput).

### Palm detection

If default Palm Detection does not work well, one can manually disable part of the trackpad by setting AreaEdge properties.

You can do this on the fly or add these parameters in the config file:

```
$ /usr/bin/synclient AreaLeftEdge=500 AreaRightEdge=2500
```

### Middle click

Three finger tap should work with [libinput](Libinput.md).

If you are still using the [xf86-input-synaptics](https://archlinux.org/packages/?name=xf86-input-synaptics) driver, you can enable three finger tapping by running:

```
$ /usr/bin/synclient TapButton1=1 TapButton2=3 TapButton3=2
```

## Graphics

UEFI results with memory changes for the Intel graphics card:

- With 32-256MB memory assignment in bios: Works.
- With 512MB memory assignment: **X11 breaks**. 1/3th upper-part of screen semi works (swapped and mis-alligned), rest is noise/snow.

Bug: <https://bugzilla.redhat.com/show_bug.cgi?id=1151757>

## QHD+ Pentile Display

Some models include a 3200x1800 (faux-3200x1800 RG/BW Pentile) QHD+ screen, which displays very tiny characters, and can make them difficult to read due to its incomplete subpixel matrix.

Desktop Environments that have native Hi-DPI support such as GNOME 3 should automatically scale text and applications to the appropriate factor of 200% (x2.0).

If you experience scaling issues (specifically with text) in Firefox and Thunderbird, add the below property in the about:config area

```
 layout.css.devPixelsPerPx=2.
```

## Function Keys

The `Fn+F7` (blank display) does not work.

The ambient light sensor button (`Fn+a`) returns:

```
 PNP0C14:00 000000ff 00000000
```

## See also

- [Debian:InstallingDebianOn/Asus/UX305FA](https://wiki.debian.org/InstallingDebianOn/Asus/UX305FA)
- [ASUS Zenbook UX303](ASUS_Zenbook_UX303.md)
- [Debian:InstallingDebianOn/Asus/UX31a](https://wiki.debian.org/InstallingDebianOn/Asus/UX31a)
- [Debian:InstallingDebianOn/Asus/UX301LA](https://wiki.debian.org/InstallingDebianOn/Asus/UX301LA)
