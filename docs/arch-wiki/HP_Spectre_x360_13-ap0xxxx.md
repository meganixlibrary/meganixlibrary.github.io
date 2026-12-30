---
title: "HP Spectre x360 13-ap0xxxx"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/HP_Spectre_x360_13-ap0xxxx"
license: "GFDL-1.3-or-later"
categories: ["HP"]
revision: 872324
updated: "2026-04-27"
---

# HP Spectre x360 13-ap0xxxx

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU | `8086:3ea0` | Yes |
| Wi-Fi | `8086:9df0` | Yes |
| Bluetooth | `8087:0aaa` | Yes |
| Mobile broadband | `8086:7560` | No |
| Audio | `8086:9dc8` | Partial |
| Touchpad | PS/2 | Yes |
| Touchscreen | `04F3:280E` | Yes |
| Webcam | `04ca:7086` | Yes |
| Card reader | `10ec:525a` | Yes |
| Fingerprint reader | `06cb:00bb` | No |

## Installation

Disable [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md): press `Esc` to bring up the menu, then `F10` for UEFI, `F9` for Boot options.

You might need to enable Legacy Boot to launch the install media, even on UEFI mode.

Disable the [microcode](Microcode.md) loading if the live environment does not start.

## Audio

This laptop requires [Sound Open Firmware](Advanced_Linux_Sound_Architecture.md#firmware) in order for the soundcard to work.

[Blacklist](Kernel_module.md#blacklisting) `snd_hda_intel` and `snd_soc_skl`.

There is still work needed to support the 4 speakers (only 2 are supported).

### Mute button

All the media keys works but the mute button does not light up.

## Mobile broadband

Some configurations include the [Intel XMM 7560](https://www.intel.com/content/dam/www/public/us/en/documents/product-briefs/xmm-7560-brief.pdf) 4G LTE modem, an updated version of [the 7360 with no Linux kernel driver](https://superuser.com/a/1337418).

## Fingerprint reader

Not supported at the moment in libfprint, there seems to be a beginning of work to support those types of fingerprint readers here [\[1\]](https://gitlab.freedesktop.org/vincenth/libfprint.git) The branch synaptics-driver-20190617 contains code that seems to be able to open the fingerprint reader (if you add the correct device id in `drivers/synaptics/synaptics.c`).

Generates an error after opening though so this is not complete yet.

## Tablet mode

Keyboard is automatically deactivated when screen is rotated to tent or tablet mode.

### Auto rotation

[Installing](Help/Reading.md#installation-of-packages) [iio-sensor-proxy](https://archlinux.org/packages/?name=iio-sensor-proxy) and [screenrotator-git](https://aur.archlinux.org/packages/screenrotator-git/) (AUR), autorotation works out of the box except for pen input (does not get rotated). Instead of screenrotator-git, you can use [this script](https://github.com/krupan/laptop-autorotate) which auto rotates the touchpad, touch screen, and pen.

### Touchscreen pressure sensitivity

The touchscreen seems to use the libinput driver by default, with which pressure sensitivity with the included HP Pen does not work. To get pressure sensitivity install [xf86-input-evdev](https://archlinux.org/packages/?name=xf86-input-evdev) and force the use of the evdev driver:

`/etc/X11/xorg.conf.d/50-touchscreen.conf`
```
Section "InputClass"
    Identifier "Touchscreen"
    MatchDevicePath "/dev/input/event11"
    Driver "evdev"
EndSection
```

The touchscreen should be at `/dev/input/event11`, but to make sure you can use a utility like [evtest](https://archlinux.org/packages/?name=evtest) and verify the location of your touchscreen by testing the input events.

## IR camera

Works with [Howdy](Howdy.md) configured to use `/dev/video2` and the patch referenced in <https://github.com/boltgolt/howdy/issues/70#issuecomment-439123621>
