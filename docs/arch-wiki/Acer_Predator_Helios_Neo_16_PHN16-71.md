---
title: "Acer Predator Helios Neo 16 PHN16-71"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Acer_Predator_Helios_Neo_16_PHN16-71"
license: "GFDL-1.3-or-later"
categories: ["Acer"]
revision: 887210
updated: "2026-10-07"
---

# Acer Predator Helios Neo 16 PHN16-71

You can buy this laptop here: [Acer Predator Helios Neo 16](https://www.acer.com/us-en/predator/laptops/helios/helios-neo-16)

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Bluetooth | `8087:0026` | Yes |
| Webcam | `0408:4035` | Yes |
| Ethernet | `10ec:2600` | Yes |
| Wi-Fi | `8086:7a70` | Yes |
| GPU (Intel) | `8086:468b` | Yes |
| GPU (NVIDIA) | `10de:28e0` | Yes |
| Touchpad |  | Yes |
| Keyboard |  | Yes |
| TPM |  | Untested |
| MicroSD-card reader |  | Untested |
| Speakers |  | Yes |
| Microphone |  | Yes |
| 3.5mm audio port |  | Partial |
| Fan-control |  | Yes |
| Keyboard RGB color |  | Yes |

## Hardware

This is as of 2025-11-30, kernel version 6.17.9.

### 3.5mm audio port

The port is able to output audio but is unable to receive inputs from a headset mic with the default settings.

After some testing, using the following kernel module parameters lets a headset microphone input be detected, but it **disables** the in-built laptop microphone.

`/etc/modprobe.d/alsa-base.conf`
```
options snd-intel-dspcfg dsp_driver=1
options snd-hda-intel model=alc255-acer-headphone-and-mic
```

### Fan control and RGB

On Windows, the fan speed and the color for the keyboard RGB backlight can be set using the proprietary [Predator Sense](https://www.acer.com/us-en/predator/predatorsense) software. There is no equivalent for this software offered by Acer for Linux.

But there are third-party kernel modules that provide fan-control and RGB functionality. These include:

- [Linuwu-Sense](https://github.com/0x7375646F/Linuwu-Sense) (an unofficial Linux kernel module for Acer gaming RGB keyboard backlight and Turbo mode for Acer Predator/Nitro), which is tested and working on this model.
- [acer-predator-turbo-and-rgb-keyboard-linux-module](https://github.com/JafarAkhondali/acer-predator-turbo-and-rgb-keyboard-linux-module) (status for this model currently unknown; some users have reported it working for them)

## Accessibility

> **Note:** Blind users should request the help of a sighted person to change firmware settings.

Press the F2 key during boot to enter the simplified UEFI menu. Press F1 to enter the "Advanced" settings and maneuver to the "Boot" category (listed on the left side of the screen). There, the boot order can be changed, and Secure Boot can be disabled.

## Firmware

[fwupd](Fwupd.md) does not support this device.

## Function Keys

| Key | Visible? | Marked? | Effect |
|---|---|---|---|
| `Fn+F1` | Yes | Yes | `XF86AudioMute` |
| `Fn+F2` | Yes | Yes | `XF86AudioLowerVolume` |
| `Fn+F3` | Yes | Yes | `XF86AudioRaiseVolume` |
| `Fn+F4` | Yes | Yes | `Super_L + l` ( tested using wev ) |
| `Fn+F5` | Yes | Yes | `XF86MonBrightnessDown` |
| `Fn+F6` | Yes | Yes | `XF86MonBrightnessUp` |
| `Fn+F7` | No | Yes | Display toggle |
| `Fn+F8` | Yes | Yes | `XF86AudioMicMute` |
| `Fn+F9` | Yes | Yes | `XF86RFKill` |
| `Fn+F10` | Yes | Yes | `XF86TouchpadOff` / `XF86TouchpadOn` |
| `Fn+F11` | No | Yes | Dim keyboard backlight |
| `Fn+F12` | No | Yes | Brighten keyboard backlight |
| `Fn+Super` | No | Yes | Turns on/off `Super` key. Also (unintentionally?) triggers `XF86MonBrightnessUp` when turning `Super` key off. |

1. Does not seem to be disabled by inhibiting `power`,`suspend`,`hibernate`,`lid-switch`, or `reboot` keys.

## See also

- [Official Acer user manual](https://global-download.acer.com/GDFiles/Document/User%20Manual/User%20Manual_Acer_2.0_A_A.pdf?acerid=638707085482391210&Step1=&Step2=&Step3=PREDATOR%20PHN16-71&OS=ALL&LC=en&BC=ACER&SC=AAP_5)
