---
title: "Dell XPS 13 2-in-1 (9315)"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Dell_XPS_13_2-in-1_(9315)"
license: "GFDL-1.3-or-later"
categories: ["Dell"]
revision: 845582
updated: "2025-08-29"
---

# Dell XPS 13 2-in-1 (9315)

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad | `0488:1035` | Yes |
| Keyboard | `0488:1035` | Yes |
| GPU | `8086:46aa` | Yes |
| Webcam |  | No |
| Bluetooth | `8087:0033` | Yes |
| Audio | `8086:51cc` | Yes |
| Wi-Fi | `8086:51f0` | Yes |
| Thunderbolt 4 |  | Yes |
| Fingerprint reader | `27c6:6382` | No |
| TPM |  | Untested |
| Accelerometer Sensor |  | Yes |
| Stylus PEN |  | Yes |

## Installation

RAID mode is enabled by default. AHCI mode **must** be used, otherwise the disks will be invisible [\[1\]](https://bbs.archlinux.org/viewtopic.php?id=242282). Using RAID mode will trigger a relevant log message in the [journal](Systemd/Journal.md).

## Accessibility

To enter the BIOS setup press `Volume down` on the keyboard, otherwise for the boot menu press the `End` key.

For more information it is advisable to visit [the service manual](Dell_XPS_13_2-in-1_(9315).md#see-also).

## Audio

[Sound Open Firmware](Advanced_Linux_Sound_Architecture.md#firmware) is required to make audio work.

## Accelerometer and ambient-light sensor

[iio-sensor-proxy](https://archlinux.org/packages/?name=iio-sensor-proxy) is required to work.

## Stylus pen (PN9315A)

Works out of the box for writing under [Wayland](Wayland.md), after configuring the `bluetooth` service. See [Bluetooth](Bluetooth.md), [libinput](Libinput.md) and [libwacom](https://archlinux.org/packages/?name=libwacom).

> **Note:** The button on top of the pen works via Bluetooth. The other buttons do not work via Bluetooth.

This button will be seen by the system as an additional key, so by customizing the keyboard shortcuts it will be possible to associate a function to it via the [ydotool](https://archlinux.org/packages/?name=ydotool) package.

[Xorg](Xorg.md) needs [Bluetooth](Bluetooth.md), [xf86-input-libinput](https://archlinux.org/packages/?name=xf86-input-libinput), [xf86-input-wacom](https://archlinux.org/packages/?name=xf86-input-wacom) and [xdotool](https://archlinux.org/packages/?name=xdotool) to associate and execute the shortcut to activate a window by pressing the pen's top button.

## Function keys

Function keys have two options in the BIOS. By default the `Fn` lock is enabled, so pressing `Fn` triggers the `F1`, `F2` etc. keys; by changing the configuration in the BIOS you can have the media keys as primary instead.

Otherwise by pressing `Fn+Esc` you can lock or unlock the `Fn` key.

| Key | Visible?¹ | Marked?² | Effect |
|---|---|---|---|
| `Fn+Esc` | Yes | Yes | Enables/Disable Fn lock |
| `Fn+F1` | Yes | Yes | Mute volume |
| `Fn+F2` | Yes | Yes | Lower volume |
| `Fn+F3` | Yes | Yes | Raise volume |
| `Fn+F4` | Yes | Yes | Mute microphone |
| `Fn+F5` | Yes | Yes | Play or Pause |
| `Fn+F6` | Yes | Yes | Increase or decrease retro bright keyboard |
| `Fn+F7` | Yes | Yes | Lower screen brightness |
| `Fn+F8` | Yes | Yes | Raise screen brightness |
| `Fn+F9` | Yes | Yes |  |
| `Fn+F10` | Yes | Yes | Screenshot |
| `Fn+F11` | Yes | Yes | Home |
| `Fn+F12` | Yes | Yes | End |

## See also

- Official service manual: <https://dl.dell.com/content/manual5075979-xps-13-9315-2-in-1-service-manual.pdf?language=en-us>
