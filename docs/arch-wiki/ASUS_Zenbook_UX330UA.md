---
title: "ASUS Zenbook UX330UA"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/ASUS_Zenbook_UX330UA"
license: "GFDL-1.3-or-later"
categories: ["ASUS"]
revision: 871313
updated: "2026-04-16"
---

# ASUS Zenbook UX330UA

This article covers configuration specific to this laptop's hardware.

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Bluetooth |  | No |
| GPU |  | Yes |
| Touchpad |  | Yes |
| Wi-Fi |  | Yes |

This page contains instructions, tips, pointers, and links for installing and configuring Arch Linux on the [Asus ZenBook UX330UA](https://www.asus.com/Laptops/ASUS-ZenBook-UX330UA/specifications/). As of this time Asus' UX330UA page is outdated. [Use Amazon's page for reference till Asus updates they site info.](https://www.amazon.com/UX330UA-AH54-13-3-inch-Ultra-Slim-Processor-Fingerprint/dp/B01M18UZF5)

Hardware reference from UX330UA-AH54 (2017 variant). 2017 Model available since **24 feb 2017**.

## Hardware lists

See [\[1\]](https://gist.github.com/Archerious/d1511100e6c128dde2d63ea9ce863b3e) for specific hardware information.

See [\[2\]](https://gist.github.com/Archerious/0efdba649f02262c7c5ed2a8c197b970) for UX330UAK (Kaby Lake) hardware information. Physically labelled with UX330UA-AH54 on laptop, but shows UX330UAK in the output of [dmesg](Core_utilities.md#essentials). See and contribute to discussion tab of this page for fixes.

## Compatibility

### Touchpad

Works after installing [xf86-input-libinput](https://archlinux.org/packages/?name=xf86-input-libinput).

If default Palm Detection does not work well, one can manually disable part of the trackpad by setting AreaEdge properties.

You can do this on the fly or add these parameters in the config file:

```
 $ synclient AreaLeftEdge=500
 $ synclient AreaRightEdge=2500
```

### Wi-Fi

Intel Dual Band Wi-Fi. See [Wireless network configuration#iwlwifi](Network_configuration/Wireless/troubleshooting-drivers-and-firmware.md#iwlwifi) for details.

### Graphics

See [Intel graphics#AccelMethod](Intel_graphics.md#accelmethod).

### QHD+ Pentile Display

Some models include a 3200x1800 (faux-3200x1800 RG/BW Pentile) screen, which displays very tiny characters, and can make them difficult to read due to its incomplete subpixel matrix.

For Firefox and Thunderbird, add the below property in the about:config area

```
 layout.css.devPixelsPerPx=2.
```

### Function Keys

Kernel 4.11.2-1-ARCH FN+f5 lowers brightness, fn+f6 increases brightness, fn+f11 lowers sound, fn+f12 increases sound. Working fine with Arch and gnome without tweaking anything.

## See also

- ASUS Zenbook UX330UA
- <https://forums.linuxmint.com/viewtopic.php?t=243645>
- <https://www.reddit.com/r/linuxhardware/comments/6aylzz/asus_zenbook_ux330uaah5q_good_for_gnulinux/>
- <https://www.reddit.com/r/linuxhardware/comments/5eqpyt/asus_ux330uaah54_anyone_running_linux_on_this_one/>
- Debian Wiki has yet to create a thread on UX330UA-AH54.
- <https://groups.google.com/forum/#!topic/nairobi-gnu/U8-8vHE3_H8>
