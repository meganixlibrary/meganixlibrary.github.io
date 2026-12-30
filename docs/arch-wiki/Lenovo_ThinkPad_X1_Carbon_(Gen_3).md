---
title: "Lenovo ThinkPad X1 Carbon (Gen 3)"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_ThinkPad_X1_Carbon_(Gen_3)"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 845917
updated: "2025-09-01"
---

# Lenovo ThinkPad X1 Carbon (Gen 3)

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad |  | Yes |
| Touchscreen |  | Yes |
| TrackPoint |  | Yes |
| Keyboard |  | Yes |
| Video | `8086:1616` | Yes |
| Webcam | `04ca:7049` | Yes |
| Ethernet |  | Untested |
| Bluetooth | `8087:0a2a` | Yes |
| Audio | `8086:160c` | Yes |
| Wi-Fi | `8086:095b` | Yes |
| Mobile broadband |  | Yes |
| Fingerprint Reader | `138a:0017` | Yes |

## Firmware

[fwupd](Fwupd.md) does not support this device yet.

To update the firmware on the device, get the latest [bootable CD](https://pcsupport.lenovo.com/us/en/products/laptops-and-netbooks/thinkpad-x-series-laptops/thinkpad-x1-carbon-20bs-20bt/downloads/ds101975) and follow the steps in [Flashing BIOS from Linux#Bootable optical disk emulation](Flashing_BIOS_from_Linux.md#bootable-optical-disk-emulation).

## Audio

Some users have experienced problems with white noise and popping/cracking sounds when audio is first played and when the computer is turned off.

To fix this, [blacklist](Kernel_module.md#blacklisting) `snd_hda_codec_realtek`.

## Mobile broadband

EM7345: SIM-Problems [\[1\]](https://thesquareplanet.com/blog/wwan-on-the-x1-carbon-3rd-gen-in-arch-linux/)

If you have trouble with the ES7345 set the following [kernel module parameter](Kernel_module.md#setting-module-options) and reboot:[\[2\]](https://forums.linuxmint.com/viewtopic.php?f=239&t=262003&p=1416825#p1416825) `cdc_ncm prefer_mbim=Y`

## GPS

N5321 is unknown EM7345 can output GPS using AT-Commands. You can use [gpsd-tcp](https://github.com/tuxmaster/gpsd-tcp) to interface to gpsd.

## Function keys

| Key | Visible?¹ | Marked?² | Effect |
|---|---|---|---|
| `Fn+Esc` | Yes | Yes | Enables Fn lock |
| `Fn` | Yes | No | `KEY_WAKEUP` |
| `Fn+F1` | Yes | Yes | `KEY_MUTE` |
| `Fn+F2` | Yes | Yes | `KEY_VOLUMEDOWN` |
| `Fn+F3` | Yes | Yes | `KEY_VOLUMEUP` |
| `Fn+F4` | Yes | Yes | `KEY_F20` |
| `Fn+F5` | Yes | Yes | `KEY_BRIGHTNESSDOWN` |
| `Fn+F6` | Yes | Yes | `KEY_BRIGHTNESSUP` |
| `Fn+F7` | Yes | Yes | `KEY_SWITCHVIDEOMODE` |
| `Fn+F8` | Yes | Yes | `KEY_WLAN` |
| `Fn+F9` | Yes | Yes | `KEY_CONFIG` |
| `Fn+F10` | Yes | Yes | `KEY_SEARCH` |
| `Fn+F11` | Yes | Yes | `KEY_SCALE` |
| `Fn+F12` | Yes | Yes | `KEY_FILE` |
| `Fn+End` | Yes | No | `KEY_INSERT` |
| `Fn+4` | Yes | No | `KEY_SLEEP` |
| `Fn+Tab` | Yes | No | `KEY_FULL_SCREEN` |
| `Fn+P` | Yes | No | `KEY_PAUSE` |
| `Fn+B` | Yes | No | `KEY_PAUSE` |
| `Fn+Space` | Yes | Yes | Change keyboard backlight |

1. The key is visible to `xev` and similar tools
2. The physical key has a symbol on it, which describes its function

## Touchpad

See [Touchpad Synaptics#Touchpad does not work after resuming from hibernate/suspend](Touchpad_Synaptics.md#touchpad-does-not-work-after-resuming-from-hibernatesuspend).

## See also

- [Dual-Booting Arch Linux on Lenovo X1 Carbon 3rd gen](https://push.cx/2015/dual-booting-arch-linux-on-lenovo-x1-carbon-3rd-gen)
- [X1C3 on Arch Linux](https://natalian.org/archives/2015/02/18/Archlinux_on_a_Lenovo_X1C3/)
- [ThinkWiki](https://www.thinkwiki.org/wiki/Category:X1_Carbon_%283rd_Gen%29)
