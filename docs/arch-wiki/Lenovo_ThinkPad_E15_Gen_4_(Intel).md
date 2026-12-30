---
title: "Lenovo ThinkPad E15 Gen 4 (Intel)"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_ThinkPad_E15_Gen_4_(Intel)"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 881233
updated: "2026-07-12"
---

# Lenovo ThinkPad E15 Gen 4 (Intel)

## Installation

[Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md) is [enabled by default in the latest Lenovo laptops](https://download.lenovo.com/pccbbs/mobiles_pdf/Enable_Secure_Boot_for_Linux_Secured-core_PCs.pdf). Thus, Secure Boot has to be disabled first if you want to install Arch Linux on this laptop, since the "Microsoft 3rd Party UEFI Certificate" is not included in the Arch Linux installer.

## Function keys

| Special Key | Visible?¹ | Marked?² | Effect |
|---|---|---|---|
| `Fn` | Yes | Yes | `XF86WakeUp` |
| `Fn+F1` | Yes | Yes | `XF86AudioMute` |
| `Fn+F2` | Yes | Yes | `XF86AudioLowerVolume` |
| `Fn+F3` | Yes | Yes | `XF86AudioRaiseVolume` |
| `Fn+F4` | Yes | Yes | `XF86AudioMicMute` |
| `Fn+F5` | Yes | Yes | `XF86MonBrightnessDown` |
| `Fn+F6` | Yes | Yes | `XF86MonBrightnessUp` |
| `Fn+F7` | Yes | Yes | `XF86Display` |
| `Fn+F8` | Yes | Yes | `XF86WLAN` |
| `Fn+F9` | Yes | Yes | `XF86Messenger` |
| `Fn+F10` | Yes | Yes | `XF86PickupPhone` |
| `Fn+F11` | Yes | Yes | `XF86HangupPhone` |
| `Fn+F12` | Yes | Yes | `XF86Favorites` |
| `Fn+Space` | No | Yes | Cycle Keyboard Backlight |
| `Fn+Escape` | No | Yes | Function Lock |

1. The key is visible to `xev` and similar tools
2. The physical key has a symbol on it, which describes its function

## General support

Check [Laptop/Lenovo](Laptop/Lenovo.md).

## Firmware

There is an [update issue](https://github.com/fwupd/firmware-lenovo/issues/463) with [fwupd](Fwupd.md).

## Audio

[Install](Help/Reading.md#installation-of-packages) [sof-firmware](https://archlinux.org/packages/?name=sof-firmware) to make the built-in speakers work.

## Power management

### Sleep

The trackpoint and trackpad will stop working after suspend. To fix this issue, change the "Sleep State" option in the BIOS to "Windows and Linux" (instead of "Linux").

### Battery control

When controlling the start and stop charging threshold using [TLP](TLP.md) or `/sys/class/power_supply/BAT0/charge_control_start_threshold` and `/sys/class/power_supply/BAT0/charge_control_end_threshold`, setting the start_threshold to a value other than 0 will result in the battery not charging anymore.

## Fingerprint reader

The fingerprint reader is [supported](https://support.lenovo.com/us/en/downloads/ds560884-goodix-fingerprint-driver-for-linux-thinkpad-e14-gen-4-e15-gen-4) using [libfprint-2-tod1-goodix-v2](https://aur.archlinux.org/packages/libfprint-2-tod1-goodix-v2/) (AUR), although the [Ubuntu Certified page says it is not](https://ubuntu.com/certified/202207-30417).
