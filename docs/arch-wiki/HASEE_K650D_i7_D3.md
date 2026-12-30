---
title: "HASEE K650D i7 D3"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/HASEE_K650D_i7_D3"
license: "GFDL-1.3-or-later"
categories: ["HASEE"]
revision: 880111
updated: "2026-06-26"
---

# HASEE K650D i7 D3

The HASEE K650D-i7-D3 is a powerful laptop, on which Arch Linux runs fine. For a lightweight window manager, some additional configuration should be setup.

## Touchpad synaptics

[xf86-input-synaptics](https://archlinux.org/packages/?name=xf86-input-synaptics) should be installed for a lightweight window manager (but not Gnome or KDE). In some cases, addition configuration is necessary for single-click, double-click and middle-click:

`/etc/X11/xorg.conf.d/70-synaptics.conf`
```
Section "InputClass"
    Identifier "touchpad"
    Driver "synaptics"
    MatchIsTouchpad "on"
        Option "TapButton1" "1"
        Option "TapButton2" "3"
        Option "TapButton3" "2"
EndSection
```

For details, see [Touchpad Synaptics](Touchpad_Synaptics.md).

## Backlight

Hot keys for backlight may need [Backlight](Backlight.md) configuration.

## Video cards

Install [bumblebee along with Nvidia and Intel drivers](Bumblebee.md). [nvidia-open-dkms](https://archlinux.org/packages/?name=nvidia-open-dkms) is recommended for auto configuration after kernel updates.

Acceleration mode of the Intel video card should be changed to "uxa", according to [Intel graphics#AccelMethod](Intel_graphics.md#accelmethod), so that firefox will not fail to scroll smoothly, and 3D games will run normally.

## Audio

After [regular sound check](Advanced_Linux_Sound_Architecture.md), additional configuration should be conducted. Run `aplay -l` to find default build-in Audio Analog Stereo. In current machine, you can find the card ID with 1 and the device ID with 0. Then following configuration file can be created as following:

`~/.asoundrc`
```
defaults.pcm.card 1
defaults.pcm.device 0
defaults.ctl.card 1
```

After that, run `alsamixer` to unmute.

## Webcam

The webcam works out of the box. In order to test the device, see [Webcam setup#Applications](Webcam_setup.md#applications).

## Software access point

A Wi-Fi access point can be created in this computer following [Software access point](Software_access_point.md). However, WPA/WPA2 will not work properly in [channel](https://en.wikipedia.org/wiki/List_of_WLAN_channels#Interference_Concerns) 1 ~ 9, so [channel](https://en.wikipedia.org/wiki/List_of_WLAN_channels#Interference_Concerns) must be set at 10 or more in the configuration:

`/etc/hostapd/hostapd.conf`
```
channel=10
```

## See also

- [Laptop](Laptop.md)
- [Microcode](Microcode.md) should be installed for cpu.
- UEFI/GPT mode is recommended for a rapid boot process; the default boot logo can be hidden under UEFI.
- Micphone should be set to 0, and webcam should be covered for potential risk.
