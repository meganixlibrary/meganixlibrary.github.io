---
title: "Lenovo ThinkPad X1 Carbon (Gen 11)"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_ThinkPad_X1_Carbon_(Gen_11)"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 831122
updated: "2025-04-05"
---

# Lenovo ThinkPad X1 Carbon (Gen 11)

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Video |  | Yes |
| Wireless |  | Yes |
| Mobile broadband |  | Untested |
| Audio |  | Yes |
| TouchPad |  | Yes |
| TrackPoint |  | Yes |
| Webcam |  | Partial |
| Fingerprint reader |  | Yes |
| Bluetooth |  | Yes |
| NFC |  | Yes |
| Touchscreen |  | Yes |

> **Warning:** Do not buy this laptop ([says even Lenovo](https://forums.lenovo.com/t5/Fedora/Fedora-on-X1-Carbon-Gen-10/m-p/5135869)) with MIPI camera (listed by Lenovo as 'Computer Vision camera') (an only option with 2.8k OLED screen but also possible with IPS screens) which does not have open source drivers and will not just work in the [coming few years](https://lore.kernel.org/lkml/YvnybHVFmpUJs4qi@kroah.com/).

The Lenovo ThinkPad X1 Carbon, 11th generation is an ultrabook introduced in December 2022. Most hardware compatibility and configuration can be directly referred to [Lenovo ThinkPad X1 Carbon (Gen 10)](Lenovo_ThinkPad_X1_Carbon_(Gen_10).md).

## CPU

Intel Total Memory Encryption works out of the box.

## Mobile broadband

This is currently untested. Please refer to [Lenovo ThinkPad X1 Carbon (Gen 10)#Mobile broadband](Lenovo_ThinkPad_X1_Carbon_(Gen_10).md#mobile-broadband).

## Function keys

In the [BIOS configuration](https://support.lenovo.com/us/en/solutions/ht074187-how-to-swap-the-fn-function-and-ctrl-control-keyboard-keys-in-bios), it is possible to swap the `Ctrl` and `Fn` keys.

For other special keys, please refer to [Lenovo ThinkPad X1 Carbon (Gen 10)#Function keys](Lenovo_ThinkPad_X1_Carbon_(Gen_10).md#function-keys).

## TrackPoint

To adjust the sensitivity (0-255) of TrackPoint:

```
# echo 64 > /sys/devices/platform/i8042/serio1/sensitivity
```

On a udev system, you can apply these changes on boot with the following rule:

```
SUBSYSTEM=="serio", DRIVERS=="psmouse", DEVPATH=="/devices/platform/i8042/serio1", ATTR{sensitivity}="64"
```

## LED

Some LEDs can be manually set under `/sys/class/leds/led_name/brightness`.

| LED | `led_name` |
|---|---|
| CapsLock | `input4::capslock` |
| Mute (F1) | `platform::mute` |
| Mic mute (F4) | `platform::micmute` |
| Keyboard backlight | `tpacpi::kbd_backlight` |
| The red dot in the lid | `tpacpi::lid_logo_dot` |
| Power | `tpacpi::power` |
| FnLock (ESC) | not supported |
| Camera indicator | not supported |
| USB Type-C charging | not supported |

## NFC

NFC works out of the box. See [NFC](NFC.md).

If there is a gray mark below the middle button of the Trackpad, the model is integrated with built-in NFC.
