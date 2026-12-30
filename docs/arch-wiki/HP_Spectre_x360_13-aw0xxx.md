---
title: "HP Spectre x360 13-aw0xxx"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/HP_Spectre_x360_13-aw0xxx"
license: "GFDL-1.3-or-later"
categories: ["HP"]
revision: 873267
updated: "2026-05-08"
---

# HP Spectre x360 13-aw0xxx

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU | `8086:8a52` | Yes |
| Wi-Fi | `8086:34f0` | Yes |
| Bluetooth | `8087:0026` | Yes |
| Audio | `8086:34c8` | Yes |
| Touchpad | `06CB:CD50` | Yes |
| Touchscreen | `04F3:29F9` | Yes |
| Pen input | `04F3:29F9` | Partial |
| Webcam | `04f2:b6a4` | Yes |
| Card Reader | `10ec:525a` | Yes |
| Fingerprint sensor | `06cb:00c9` | Experimental |

This is the late 2019 edition of the Spectre x360 from HP (13-aw0xxx).

- Intel i7-1065G7 Ice Lake
- 4K OLED Touchscreen with Elantech pen
- Intel Iris Plus Graphics
- 2 Speaker Sound
- 2 USB-C, Thunderbolt 3 Ports
- 1 USB-A
- TPM 2
- Synaptics Fingerprint Sensor

This article covers specific configuration of this laptop. Currently based on experience with BIOS F.13.

## Installation

Disable [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md) in the UEFI (`ESC` to bring up menu, then `F10` for UEFI and/or `F9` for Boot options) and follow the [installation guide](https://wiki.archlinux.org/title/Installation_guide) as usual.

## Display

See [HiDPI](HiDPI.md).

### Backlight

OLED panels do not have backlight, they get dimmed via PWM. With kernel 5.7+ you can add `i915.invert_brightness=1` to the list of [kernel parameters](Kernel_parameters.md) to make backlight controls work natively. This option may not be needed on future kernels.

On older kernels you will have to use `icc-brightness` (see [Backlight#Color correction](Backlight.md#color-correction)) and let it manage color profiles.

### Color profile

A calibrated ICC color profile is available from [NotebookCheck.net](https://www.notebookcheck.net/HP-Spectre-x360-13-aw0013dx-Convertible-Review-Powered-by-Intel-Ice-Lake.448605.0.html) in the Display section of the article ([direct link](https://www.notebookcheck.net/uploads/tx_nbc2/DISPLAY1_54.icm)).

### Auto Rotation

Installing [iio-sensor-proxy](https://archlinux.org/packages/?name=iio-sensor-proxy) works out of the box on Gnome. See [Tablet PC#Automatic rotation](Tablet_PC.md#automatic-rotation) for more details.

## Audio

This laptop requires [Sound Open Firmware](Advanced_Linux_Sound_Architecture.md#firmware) in order for the soundcard to work.

This laptop has a Realtek ALC285 codec with a 2 speaker system and digital microphone array built in.

## Fingerprint reader

Experimentally supported via [vojtapl's fprintd fork](https://github.com/vojtapl/libfprint/) which integrates their [reverse engineering](https://github.com/vojtapl/synaTudorMiS) work on this family of fingerprint readers.

Install [libfprint-vojtapl-synatudormis-git](https://aur.archlinux.org/packages/libfprint-vojtapl-synatudormis-git/) (AUR) instead of [libfprint](https://archlinux.org/packages/?name=libfprint) and then follow the rest of the [Fprint](Fprint.md) instructions to configure like normal.

## IR camera login

Works with [Howdy](Howdy.md) configured to use `/dev/video2`.

## HP Tilt Pen

As of June 2020 the HP Tilt Pen is supported by the development version of [libwacom](https://archlinux.org/packages/?name=libwacom). You can still apply [the changes](https://github.com/linuxwacom/libwacom/pull/251) manually.

Pressure sensitivity and tilt to erase are working, but the buttons on the pen are not correctly mapped. When put into presentation mode it is recognized as a Bluetooth mouse but it does not move the cursor or emit events.

## Function keys

| Key | Visible?¹ | Marked?² | Effect |
|---|---|---|---|
| `Fn+F1` | No | Yes | Toggles HP Sure View privacy screen |
| `Fn+F2` | Yes | Yes | `XF86MonBrightnessDown` |
| `Fn+F3` | Yes | Yes | `XF86MonBrightnessUp` |
| `Fn+F5` | No | Yes | Cycles keyboard backlights between high, low, and off |
| `Fn+F6` | Yes | Yes | `XF86AudioMute` |
| `Fn+F7` | Yes | Yes | `XF86AudioLowerVolume` |
| `Fn+F8` | Yes | Yes | `XF86AudioRaiseVolume` |
| `Fn+F9` | Yes | Yes | `XF86AudioPrev` |
| `Fn+F10` | Yes | Yes | `XF86AudioPlay` |
| `Fn+F11` | Yes | Yes | `XF86AudioNext` |
| `Fn+F12` | Yes | Yes | `XF86AudioMicMute` |
| `Fn+Shift_R` | Yes | Yes | `Pause` |

1. The key is visible to `xev` and similar tools.
2. The physical key has a symbol on it, which describes its function.

### Other mappings

The following keys are physically marked, but must be remapped by the [desktop environment](Desktop_environment.md).

| Key | Visible?¹ | Marked?² | Effect |
|---|---|---|---|
| `Fn+F4` | No | Yes | Cycles display mode |

1. The key is visible to `xev` and similar tools.
2. The physical key has a symbol on it, which describes its function.

## See also

- [intel_backlight does not enable DPCD backlight control mode by default on this laptop's panel](https://gitlab.freedesktop.org/drm/intel/-/issues/28). Additional patches [here](https://gitlab.freedesktop.org/drm/intel/-/issues/510).
