---
title: "ASUS ROG Zephyrus G16 (2023) GU603"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/ASUS_ROG_Zephyrus_G16_(2023)_GU603"
license: "GFDL-1.3-or-later"
categories: ["ASUS"]
revision: 870446
updated: "2026-04-03"
---

# ASUS ROG Zephyrus G16 (2023) GU603

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad |  | Yes |
| Keyboard |  | Yes |
| GPU (Intel) | `8086:a720` | Yes |
| GPU (NVIDIA) | `10de:28e0` | Yes |
| Webcam | `0408:30c3` | Yes |
| Ethernet | `10ec:8168` | Yes |
| Wi-Fi | `8086:51f1` | Yes |
| Bluetooth | `8087:0033` | Yes |
| SD-card reader | `17a0:9755` | Yes |
| Audio (Intel) | `8086:51ca` | Yes |
| Audio (NVIDIA) | `10de:22be` | Yes |

## Installation

Before installing Arch Linux, it may be required to [disable the built-in Intel Rapid Storage Technology drivers in the BIOS](ASUS_ROG_Zephyrus_G16_(2023)_GU603.md#disable-irst-drivers).

> **Note:** Disabling the NVIDIA GPU at any point will disable the HDMI port, and the USB-C port closest to the 3.5mm aux jack.

## Accessibility

## Firmware

During boot, press `F2` or `Del` to enter the BIOS menu. You can also press `Esc` to select the boot device.

Out of the box, the laptop has a boot animation with audio. In the BIOS setup menu, you can disable the audio by navigating to Advanced Mode (`F7`), and setting *Animation Post Logo Audio* in the *Advanced* tab to *Disabled*. You cannot disable the animation.

### Disable IRST drivers

In the BIOS setup menu, you can disable the IRST drivers by navigating to Advanced Mode (`F7`) , and set *Enable VMD Controller* in the *VMD Setup menu* on the *Advanced tab* to *Disabled*.

## Audio

Audio functions out of the box from kernel versions starting from 6.7. For older kernels, see [the fix on ASUS Linux Wiki](https://asus-linux.org/guides/cirrus-amps/) if you experience distorted audio, which is likely due to bass speakers or the amplifier not initializing correctly.

Audio from the internal speakers is handled by the Intel card, while external monitors connected through the HDMI or USB-C port closest to the 3.5mm aux jack are handled by the NVIDIA card.

## Keyboard LED

Should work out of the box with the latest version of [asusctl](Asusctl.md).

## Function keys

| Key | Visible? | Marked? | Effect |
|---|---|---|---|
| Volume Up¹ | Yes | Yes | `XF86AudioRaiseVolume` |
| Volume Down¹ | Yes | Yes | `XF86AudioLowerVolume` |
| Mic Mute¹ | Yes | Yes | `XF86AudioMicMute` |
| ROG Logo¹ | Yes | No | `XF86Launch1` |
| `Fn+Super` | Yes | Yes | Toggles Super lock |
| `Fn+F1` | Yes | Yes | `XF86AudioMute` |
| `Fn+F2` | Yes | Yes | `XF86KbdBrightnessDown` |
| `Fn+F3` | Yes | Yes | `XF86KbdBrightnessUp` |
| `Fn+F4` | Yes | No | `XF86Launch3` |
| `Fn+F5` | Yes | No | `XF86Launch4` |
| `Fn+F6` | Yes | No | `Super + Shift + S` |
| `Fn+F7` | Yes | Yes | `XF86MonBrightnessDown` |
| `Fn+F8` | Yes | Yes | `XF86MonBrightnessUp` |
| `Fn+F9` | Yes | No | `Super + P` |
| `Fn+F10` | Yes | No | `F21` |
| `Fn+F11` | Yes | Yes | `XF86Sleep` |
| `Fn+F12` | Yes | Yes | `XF86RFKill` |
| `Fn+Up` | Yes | Yes | `PageUp` |
| `Fn+Down` | Yes | Yes | `PageDown` |
| `Fn+Left` | Yes | Yes | `Home` |
| `Fn+Right` | Yes | Yes | `End` |
| `Fn+RCtrl` | Yes | Yes | `XF86MenuKB` |

1. These are the special keys positioned above the fuller layout, sometimes labeled with M1 to M4 (with no effect to operation).

## See also

- Linux Hardware Database probe: <https://linux-hardware.org/?probe=92ccc6c494>
- Fixing sound in 2023 ASUS laptops: <https://asus-linux.org/guides/cirrus-amps/>
