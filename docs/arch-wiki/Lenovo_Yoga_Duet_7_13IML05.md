---
title: "Lenovo Yoga Duet 7 13IML05"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_Yoga_Duet_7_13IML05"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 831201
updated: "2025-04-05"
---

# Lenovo Yoga Duet 7 13IML05

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU | `8086:9b41` | Yes |
| Touchpad | `17ef:60f8` | Yes |
| Webcam front | `1bcf:2cc6` | Yes |
| Webcam rear | `0bda:5613` | Yes |
| Wi-Fi | `8086:02f0` | Yes |
| Bluetooth | `8087:0026` | Yes |
| Audio | `8086:02c8` | Yes |
| Touchscreen |  | Yes |
| MicroSD card reader | `1217:8621` | Untested |
| Sensors | `8086:02fc` | Yes |

The Lenovo Yoga Duet 7 13IML05 is a 2-in-1 convertible laptop introduced in late 2019. It features a 13" 16:10 2160x1350 WQHD multi-touch touchscreen, Intel 10th-gen Comet Lake Core processors and integrated [Intel UHD 620 graphics](Intel_graphics.md). Its detachable keyboard/touchpad unit features Bluetooth connectivity and may be used detached from the main tablet unit.

To ensure you have this version, [install](Help/Reading.md#installation-of-packages) the package [dmidecode](https://archlinux.org/packages/?name=dmidecode) and run:

`# dmidecode -t system | grep Version`
```
       Version: Yoga Duet 7 13IML05
```

Note: Lenovo Yoga Duet 7i is a different laptop, with much worse support.

## Firmware

The BIOS is accessed by repeatedly pressing the `F2` key during system boot when the display powers up and before the *Lenovo* logo is displayed on the screen.

The boot menu to choose the boot device is accessed by repeatedly pressing the `F12` key during system boot when the display powers up and before the *Lenovo* logo is displayed on the screen.

## Accessibility

The BIOS user interface is graphical. An option to switch to a text-based GUI is not provided. However, the options may be selected with the arrow keys and the values changed with the `F5` and `F6` keys.

## Suspend / Standby

See [Power management/Suspend and hibernate#Changing suspend method](Power_management/Suspend_and_hibernate.md#changing-suspend-method).

## Audio

The speakers, the headphones connector and the microphones work once [Sound Open Firmware](Advanced_Linux_Sound_Architecture.md#firmware) is installed.

## Enabling automatic screen rotation under GNOME and Wayland

Install the [iio-sensor-proxy](https://archlinux.org/packages/?name=iio-sensor-proxy) package. The screen will now automatically rotate and keyboard/touchpad input will be disabled when the keyboard/touchpad unit is folded back in tablet mode. If the screen does not rotate automatically, try running

```
$ gsettings set org.gnome.settings-daemon.peripherals.touchscreen orientation-lock false
```

Alternatively, use `Super+o` to toggle lock state.

> **Note:** GNOME 40 has a regression in the [mutter](https://archlinux.org/packages/?name=mutter) package that prevents screen rotation from working. See <https://gitlab.gnome.org/GNOME/mutter/-/merge_requests/1846> for more information.

## Function keys

| Key | Visible?¹ | Marked?² | Effect |
|---|---|---|---|
| `Esc` | No | Yes | Enables Fn lock |
| `F1` | Yes | Yes | `XF86AudioMute` |
| `F2` | Yes | Yes | `XF86AudioLowerVolume` |
| `F3` | Yes | Yes | `XF86AudioRaiseVolume` |
| `F4` | Yes | Yes | `XF86AudioMicMute` |
| `F5` | Yes | Yes | `XF86MonBrightnessDown` |
| `F6` | Yes | Yes | `XF86MonBrightnessUp` |
| `F7` | Yes | Yes | `XF86Display` |
| `F8` | Yes | Yes | `XF86RFKill`, toggles soft-block Wi-Fi and Bluetooth |
| `F9` | Yes | Yes | `XF86Tools` |
| `F10` | Yes | Yes | `XF86Lock` |
| `F11` | No | Yes | `Ctrl+Alt+Tab` |
| `F12` | Yes | Yes | `XF86Calc` |
| `Fn+4` | Yes³ | No | `XF86Sleep` |
| `Fn+Space` | No | Yes | Toggle Keyboard Backlight |
| `Fn+Left Arrow` | Yes | Yes | `Home` |
| `Fn+Right Arrow` | Yes | Yes | `End` |
| `Fn+Up Arrow` | Yes | Yes | `Home` |
| `Fn+Down Arrow` | Yes | Yes | `End` |

1. The key is visible to `xev` and similar tools
2. The physical key has a symbol on it, which describes its function
3. systemd-logind handles this by default
