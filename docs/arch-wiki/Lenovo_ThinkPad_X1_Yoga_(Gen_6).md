---
title: "Lenovo ThinkPad X1 Yoga (Gen 6)"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_ThinkPad_X1_Yoga_(Gen_6)"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 845929
updated: "2025-09-01"
---

# Lenovo ThinkPad X1 Yoga (Gen 6)

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad | `06cb:00fc` | Yes |
| TrackPoint |  | Yes |
| Keyboard |  | Yes |
| Video | `8086:9a49` | Yes |
| Webcam | `04f2:b6ea` | Yes |
| Bluetooth | `8087:0026` | Yes |
| Wi-Fi | `8086:a0f0` | Yes |
| Audio | `8086:a0c8` | Yes |
| Mobile broadband | `1eac:1001` | Yes |
| Fingerprint reader | `06cb:00fc` | Yes |
| Accelerometer |  | Yes |

The 6th generation of the Lenovo Thinkpad X1 Yoga is an Intel based 2-in-1 laptop with a 14 inches touch screen introduced in 2021. The laptop screen can be folded over transforming the device in a tablet like tool, and it comes with a stylus as an extra form of input. It uses the Intel Iris Xe graphics card and the 11th generation of Intel processors.

## Accessibility

The UEFI setup utility presents modern graphic and mouse support. You can switch back to the classic text-mode user interface from withing the setup utility in order to increase compatibility with screen readers. A sighted person should support with changing this setting. The modern graphical mode is the factory default.

## Firmware

[In August of 2018 Lenovo has joined](https://blogs.gnome.org/hughsie/2018/08/06/please-welcome-lenovo-to-the-lvfs/) the [Linux Vendor Firmware Service (LVFS)](https://fwupd.org/) project, which enables firmware updates from within the OS. BIOS updates (and possibly other firmware such as the Thunderbolt controller) can be queried for and installed through [fwupd](Fwupd.md).

## Audio

This laptop requires [Sound Open Firmware](Advanced_Linux_Sound_Architecture.md#firmware) in order for the soundcard to work.

## Accelerometer

To make this devices work with GNOME you need to install [iio-sensor-proxy](https://archlinux.org/packages/?name=iio-sensor-proxy) package.

This will allow the display to rotate as the device is oriented in different direction.

## Infrared camera

This device includes an infrared camera for face-unlocking with [howdy](Howdy.md). The built-in **Chicony Electronics** webcam works out-of-the-box. Choose the device `/dev/video2` to use the infrared camera.

If the infrared emitter doesn't flash visibly while using the infrared camera, you can use [linux-enable-ir-emitter](https://aur.archlinux.org/packages/linux-enable-ir-emitter/) (AUR) to enable it.

## Function keys

| Key | Visible?¹ | Marked?² | Effect |
|---|---|---|---|
| `Fn+Esc` | No | Yes | Enables Fn lock |
| `Fn+F1` | Yes | Yes | `XF86AudioMute` |
| `Fn+F2` | Yes | Yes | `XF86AudioLowerVolume` |
| `Fn+F3` | Yes | Yes | `XF86AudioRaiseVolume` |
| `Fn+F4` | Yes | Yes | `XF86AudioMicMute` |
| `Fn+F5` | Yes | Yes | `XF86MonBrightnessDown` |
| `Fn+F6` | Yes | Yes | `XF86MonBrightnessUp` |
| `Fn+F7` | Yes | Yes | `XF86Display` |
| `Fn+F8` | Yes | Yes | `XF86WLAN` |
| `Fn+F12` | Yes | Yes | `XF86Favorites` |
| `Fn+B` | Yes | No | `Break` |
| `Fn+D` | No | No | toggle Privacy Guard |
| `Fn+H` | No | No | toggle performance mode⁴ |
| `Fn+K` | Yes | No | `ScrollLock` |
| `Fn+L` | No | No | toggle low-power mode⁴ |
| `Fn+M` | No | No | toggle balanced mode⁴ |
| `Fn+P` | Yes | No | `Pause` |
| `Fn+S` | Yes | No | `SysRq` |
| `Fn+4` | Yes³ | No | `XF86Sleep` |
| `Fn+Space` | No | Yes | toggle keyboard backlight |
| `Fn+Left Arrow` | Yes | No | `Home` |
| `Fn+Right Arrow` | Yes | No | `End` |

1. The key is visible to `xev` and similar tools
2. The physical key has a symbol on it, which describes its function
3. systemd-logind handles this by default
4. This can be checked by running `cat /sys/firmware/acpi/platform_profile`
