---
title: "HP ENVY TouchSmart 17-j113tx"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/HP_ENVY_TouchSmart_17-j113tx"
license: "GFDL-1.3-or-later"
categories: ["HP"]
revision: 845589
updated: "2025-08-29"
---

# HP ENVY TouchSmart 17-j113tx

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU (Intel) | `8086:0416` | Yes |
| GPU (NVIDIA) | `10de:1292` | Yes |
| Audio | `8086:8c20` | Yes |
| Touchscreen | `0eef:a802` | Yes |
| Ethernet | `10ec:8168` | Yes |
| Wi-Fi | `8086:08b1` | Yes |
| Bluetooth | `8087:07dc` | Yes |
| Card Reader | `10ec:5227` | Untested |
| Webcam | `0bda:5775` | Yes |
| Fingerprint Sensor | `138a:0050` | Untested |

This page applies to the [HP ENVY TouchSmart 17-j113tx](https://support.hp.com/us-en/product/HP-ENVY-TouchSmart-17-j100-Notebook-PC-series/5425742/model/6663758).

## Touchscreen

The integrated display includes a [Touchscreen](Touchscreen.md).

> **Note:** When working with the laptop lid closed, the touchscreen sends spurious touch events. It is recommended to disable touchscreen input when the lid is closed and re-enable it when the lid is opened (using e.g. `xinput --disable` and `xinput --enable` respectively). Touchscreen calibration has not (yet) been tested.

## Audio

The laptop has integrated 4.1 speakers. Stereo sound works successfully from the front two speakers without intervention under [ALSA](Advanced_Linux_Sound_Architecture.md).

The other speakers are not recognised or used by default; they can be mapped using the [hdajackretask](Advanced_Linux_Sound_Architecture.md#reconfiguring-inputoutput-ports) utility from the [alsa-tools](https://archlinux.org/packages/?name=alsa-tools) package, and it appears the correct combination is the same as for other contemporary HP ENVY models:

| Pin ID | Override Mapping |
|---|---|
| 0x0d | Internal speaker |
| 0x0f | Internal speaker (Back) |
| 0x10 | Internal speaker (LFE) |

## Function keys

The integrated numeric keypad is dual-function, and defaults to scrolling actions unless `NumLock` is enabled. There is no `ScrollLock` key and there is no indicator light for `NumLock`.

The integrated Function keys are also dual-function, and default to either system control actions or assigned Functions depending on what is configured in the Firmware Setup Utility (reversible at runtime by using the `Fn` key in combination). The system control actions are:

| Key(s) | Control Action | Status (assuming appropriate software) |
|---|---|---|
| `F1` | `Super+F1` | No hardware action by default, but may trigger a software action (meant to be a 'Help' key under Windows). |
| `F2`, `F3` | Monitor Brightness Down/Up | Works for integrated display. |
| `F4` | `Super+P` | No hardware action by default, but may trigger a software action (meant to switch video output under Windows). |
| `F5` |  | Not captured (activates and deactivates the keyboard backlight, which appears to be hardware controlled). |
| `F6`, `F7`, `F8` | Volume Mute/Down/Up | Works, including the LED that shows when volume is muted. |
| `F9`, `F10`, `F11` | Media Previous/Play/Next | Works. |
| `F12` |  | Not captured (activates and deactivates Wi-Fi and Bluetooth transceivers, with a LED that changes depending on this state). |

## Fingerprint sensor

Currently not supported by [Fprint](Fprint.md), according to the project website. The [libfprint-git](https://aur.archlinux.org/packages/libfprint-git/) (AUR) package may offer some hope, but this has not (yet) been tested on this model.
