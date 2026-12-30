---
title: "Lenovo ThinkPad P14s (AMD) Gen 7"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_ThinkPad_P14s_(AMD)_Gen_7"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 882902
updated: "2026-08-06"
---

# Lenovo ThinkPad P14s (AMD) Gen 7

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU | `1002:1114` | Yes |
| Wi-Fi | `14c3:7925` / `0e8d:e025` | Yes |
| Bluetooth | `14c3:7925` / `0e8d:e025` | Yes |
| Ethernet | `10ec:8168` / `0bda:8153` | Yes |
| Audio (onboard) | `1022:15e3` | Yes |
| Audio (passthrough) | `1002:1640` | Yes |
| [TrackPoint](TrackPoint.md) | (generic ID) | Yes |
| Touchpad | `06cb:d007` | Yes |
| [Touchscreen](Touchscreen.md) | `1DA0:3005` | Yes |
| Webcam | `30c9:0123` | Yes |
| [TPM](Trusted_Platform_Module.md) | `1022:17e0` | Yes |
| Fingerprint reader | `06cb:00f9` | Yes |
| [Smartcard reader](Smartcards.md) |  | Untested |
| [NFC](NFC.md) |  | Untested |

**Model Number:** `21X0CTO1WW`

This article covers the installation and configuration of [Arch Linux](https://wiki.archlinux.org/title/Arch_Linux) on the Lenovo ThinkPad P14s (AMD) Gen 7 laptop.

For a general overview of ThinkPad-related articles and recommendations, see [Laptop/Lenovo](Laptop/Lenovo.md).

## Firmware

This model is fully compatible with [fwupd](Fwupd.md).

Run the following command to detect system components: `fwupdmgr get-devices`

This will detect:

- System Firmware
- UEFI BIOS
- Webcam
- Fingerprint sensor
- CPU/GPU
- TPM
- NVMe controller

## CPU frequency scaling

The "Active" profile from the [amd_pstate](CPU_frequency_scaling.md#amd_pstate) scaling driver should be used by default, without additional configuration needed. Ensure [amd-ucode](https://archlinux.org/packages/?name=amd-ucode) is installed.

## Touchscreen

> **Note:** Not all variations of this model have a touchscreen.

See [Touchscreen](Touchscreen.md) for additional information.

## Smartcard reader

Untested: follow instructions from [smartcards](Smartcards.md).

## Fingerprint reader

Follow [fprintd](Fprint.md) documentation.

## NFC

Untested: for more information, see [NFC](NFC.md).

## Power management

### Sleep modes

#### S3 vs s2idle Sleep

S3 (`deep`) sleep not supported by this CPU, and as such there is no BIOS parameter for sleep mode selection.

`s2idle`, a.k.a. `S0ix` works out of the box with kernel 6.17.1.

Sleep power consumption varies based on OS and peripheral sleep management. `s2idle` power consumption on this CPU can be debugged with [one of AMD's Linux debug tools](https://git.kernel.org/pub/scm/linux/kernel/git/superm1/amd-debug-tools.git/about/).

#### Hibernation

Works as expected.

### Battery management

#### Charge thresholds

Battery charge thresholds can be set using:

- [TLP](TLP.md)
- [KDE](KDE.md) power management
- [GNOME](GNOME.md) power management

#### Power profiles

> **Note:** TLP and power-profiles-daemon are conflicting. Choose one method.

TLP, especially with [tlpui](https://archlinux.org/packages/?name=tlpui) has seamless integration, easy and reliable configuration. [power-profiles-daemon](https://archlinux.org/packages/?name=power-profiles-daemon), on the other hand, whereas integrated in Gnome and KDE, does not offer (yet) as many options as tlp.

##### TLP

Install [tlp](https://archlinux.org/packages/?name=tlp), then [start/enable](Help/Reading.md#control-of-systemd-units) the `tlp` service.

Optionally, install [tlpui](https://archlinux.org/packages/?name=tlpui) for configuration. You could also apply a [user-provided](https://gist.github.com/kikislater/4de3d79b0459681933ba630e29bcb0e0) tlp configuration for P14s Gen5 (put in `/etc/tlp.d`).

##### Power Profiles Daemon

Install [power-profiles-daemon](https://archlinux.org/packages/?name=power-profiles-daemon), then [start/enable](Help/Reading.md#control-of-systemd-units) the `power-profiles-daemon` service.

## Function keys

| Key | Visible?¹ | Marked?² | Effect | Note |
|---|---|---|---|---|
| `Fn` | Yes | Yes | `XF86WakeUp` | Can be swapped with left Ctrl in BIOS |
| `Fn+4` | Yes | No | `XF86Sleep` |  |
| `Fn+Esc` | Yes | Yes | Toggles Fn lock | Has status led |
| `Fn+F1` | Yes | Yes | `XF86AudioMute` | Has status led |
| `Fn+F2` | Yes | Yes | `XF86AudioLowerVolume` |  |
| `Fn+F3` | Yes | Yes | `XF86AudioRaiseVolume` |  |
| `Fn+F4` | Yes | Yes | `XF86AudioMicMute` | Has status led |
| `Fn+F5` | Yes | Yes | `XF86MonBrightnessDown` |  |
| `Fn+F6` | Yes | Yes | `XF86MonBrightnessUp` |  |
| `Fn+F7` | Yes | Yes | `XF86Display` |  |
| `Fn+F8` | Yes | Yes | Cycles [power profiles](Lenovo_ThinkPad_P14s_(AMD)_Gen_7.md#power-profiles) | Marked with "mode" |
| `Fn+F9` | Yes | Yes | `Print` |  |
| `Fn+F10` | Yes | Yes | `XF86SelectiveScreenshot` | Marked with a square selection icon |
| `Fn+F11` | Yes | Yes | `XF86LinkPhone` | Marked with a multi-device icon |
| `Fn+F12` | Yes | Yes | `XF86Favorites` | Marked with a star icon |
| `Fn+Tab` | Yes | No | `XF86FullScreen` |  |
| `Fn+Left` | Yes | No | `Home` |  |
| `Fn+Right` | Yes | No | `End` |  |
| `Fn+P` | Yes | No | `Pause` |  |
| `Fn+S` | Yes | No | `Sys_Req` |  |
| `Fn+K` | Yes | No | `Scroll_Lock` |  |
| `Fn+B` | Yes | No | `Break` |  |
| `Fn+Copilot` | Yes | Yes | `Menu` |  |
| `Fn+Space` | Yes | Yes | Changes keyboard backlight level (if supported by the keyboard model) |  |
| `Copilot` | Yes | Yes | `Super_L+F23` | See [Input remap utilities](Input_remap_utilities.md) for a list of utilities to remap to something more useful. |

1. The key is visible to [xev](Keyboard_input.md#identifying-keycodes-in-xorg) or [wev](https://archlinux.org/packages/?name=wev) and similar tools.
2. The physical key has a symbol on it, which describes its function.

## See also

- [Lenovo ThinkPad P14s (AMD) Gen 6](Lenovo_ThinkPad_P14s_(AMD)_Gen_6.md)
