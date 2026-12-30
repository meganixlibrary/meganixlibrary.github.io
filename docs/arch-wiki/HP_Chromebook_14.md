---
title: "HP Chromebook 14"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/HP_Chromebook_14"
license: "GFDL-1.3-or-later"
categories: ["HP", "Chrome OS devices"]
revision: 872321
updated: "2026-04-27"
---

# HP Chromebook 14

The HP Chromebook 14 (and newer chromebooks in general) features a "legacy boot" mode that makes it easy to boot Linux and other operating systems. The legacy boot mode is provided by the [SeaBIOS](https://en.wikipedia.org/wiki/SeaBIOS) payload of coreboot. [SeaBIOS](https://seabios.org/) behaves like a traditional BIOS that boots into the GPT of a disk, and from there into your standard [boot loaders](Arch_boot_process.md#boot-loader) like [Syslinux](Syslinux.md) and [GRUB](GRUB.md).

## Installation

Go to the [Chromebook](Chrome_OS_devices.md) page, read the [Introduction](Chrome_OS_devices.md#introduction) and continue by following the [Installation](Chrome_OS_devices.md#installation) guide.

## Post Installation Configuration

For information on general Chromebook post installation configuration (hotkeys, power key handling ...) see [Post installation configuration](Chrome_OS_devices.md#post-installation-configuration) on the [Chromebook](Chrome_OS_devices.md) page.

### Touchpad Configuration

Add the Xorg touchpad configuration below for better usability (higher sensitivity).

`/etc/X11/xorg.conf.d/50-cros-touchpad.conf`
```
Section "InputClass"
    Identifier      "touchpad peppy cyapa"
    Driver          "synaptics"
    MatchIsTouchpad "on"
    MatchDevicePath "/dev/input/event*"
    MatchProduct    "cyapa"
    Option          "FingerLow" "10"
    Option          "FingerHigh" "10"
EndSection
```

Reboot for the touchpad to become operational.

### Keyboard Keymapping Fix

We will create a custom hwdb config file to bypass the default mapping in `/usr/lib/udev/hwdb.d/60-keyboard.hwdb` of the keys between escape and power so they will work as `F1` to `F10` and the search button as `Super_L` (aka `Mod4`.

Creating the following configuration file:

`/etc/udev/hwdb.d/90-chromebook-keyboard-fix.hwdb`
```
# Chromebook 14 fix
evdev:atkbd:dmi:bvn*:bvr*:bd*:svnHewlett-Packard*:pnFalco:pvr*
 KEYBOARD_KEY_3b=f1
 KEYBOARD_KEY_3c=f2
 KEYBOARD_KEY_3d=f3
 KEYBOARD_KEY_3e=f4
 KEYBOARD_KEY_3f=f5
 KEYBOARD_KEY_40=f6
 KEYBOARD_KEY_41=f7
 KEYBOARD_KEY_42=f8
 KEYBOARD_KEY_43=f9
 KEYBOARD_KEY_44=f10
 KEYBOARD_KEY_db=leftmeta
```

Then follow the steps at [Map scancodes to keycodes#Using udev](Map_scancodes_to_keycodes.md#using-udev).

### Adding hotkeys back

Once you have applied the above fix you can set the function and arrow keys to act similar to how they are in ChromeOS using a modifier key. The example below uses `Mod4` (Search on the chromebook's keyboard). This can be changed to `Ctrl` or `Alt` if you prefer.

See [Chrome OS devices#Using Xbindkeys](Chrome_OS_devices.md#using-xbindkeys).

To make the change permanent, see [Xbindkeys#Making changes permanent](Xbindkeys.md#making-changes-permanent).

## Locating the Write-Protect Screw

> **Warning:** There are 4 hidden screws under rubber stubs (not the rubber feet) at the bottom.

- Remove the visible screws and another 4 hidden screws under rubber stubs (not the rubber feet) at the bottom.
- Flip the laptop right side up and use a thin blunt object to pry the keyboard surface from the bottom half.
- The bios screw is located to the left of the fan, it can be recognized by the fact that the copper circle it sits on is split in half "( )" vs "O". The screw connects the two halves, making the bios unwritable.
- Once this screw is removed, it is advisable to unplug the battery and plug it back in to ensure that the removal is recognized.

See disassembly pictures [\[1\]](https://imgur.com/a/aGSQC), [\[2\]](https://imgur.com/a/hFq7S) and [the location of the write-protect screw](https://web.archive.org/web/20210225012710/http://i290.photobucket.com/albums/ll257/bond304/IMG_5313_zpsacbb2723.jpg).

## See also

- [A HOWTO for replacing SSD](https://chromebook-falco.blogspot.com.es/2013/11/here-are-mechanics-of-ngff-ssd-removal.html)
- [A log of how to replace ChromeOS with Arch Linux](https://web.archive.org/web/20200906001034/https://github.com/somenxavier/falco/wiki/Events-log)
- [Disassembly for replacing the screen](https://www.youtube.com/watch?v=efbM9dkDvSU)
- [Disassembly instructions (official)](https://web.archive.org/web/20250814165308/https://h10032.www1.hp.com/ctg/Manual/c03936089.pdf)
