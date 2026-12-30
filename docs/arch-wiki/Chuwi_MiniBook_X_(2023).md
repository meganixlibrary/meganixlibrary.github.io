---
title: "Chuwi MiniBook X (2023)"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Chuwi_MiniBook_X_(2023)"
license: "GFDL-1.3-or-later"
categories: ["Chuwi"]
revision: 880075
updated: "2026-06-25"
---

# Chuwi MiniBook X (2023)

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad |  | Yes |
| Keyboard |  | Yes |
| GPU | `8086:4E61` | Yes |
| Webcam | `1B0A:2BC9` | Yes |
| Bluetooth | `8087:0026` | Yes |
| Audio | `8086:4DC8` | Yes |
| Wi-Fi | `8086:4DC8` | Yes |

## Installation

> **Note:** This device does not ship with USB Type-A connectors.

The default BIOS options are correct. In order to bring the UEFI Boot screen selection, tap the `Esc` key, and using the right arrow key, go to the last page, then select the desired option in the *Boot Override* section. The device does not contain any USB Type-A port, use a USB-C dock in order to plug in the Flash Memory via USB. The device supports booting from SD cards via an USB-C Dock.

## Firmware

> **This article or section needs expansion.** **Reason:** Simply mention what parts are supported, instead of having unnecessary temporal anchors that will need eventual maintenance. (Discuss in [Talk:Chuwi MiniBook X (2023)](https://wiki.archlinux.org/title/Talk:Chuwi_MiniBook_X_%282023%29))

[fwupd](Fwupd.md) supports parts on this device, though, as of writing, no updates were provided.

## Screen rotation

Upon exiting the BIOS the device screen is rotated counter-clockwise. In order to correct that, see [Tablet PC#Screen rotation](Tablet_PC.md#screen-rotation).

## Garbled screen on resume

Sometimes, when using particular kernels, built-in screen looks like it was physically damaged when coming out of shallow sleep. **Workaround:** Tap the sleep button, then wake the computer using the built-in keyboard. It should start working again.

## Other issues

### USB-C Charging

The device has two USB Type-C ports on the right hand side. One of the ports is labelled as power input. The second one is not. The first port supports original packaged charger. Both support charging via USB Power Delivery (PD).

> **Warning:** This device may ship with a power adapter that runs a fixed high voltage over USB-C and is not an actual PD adapter. Such chargers may damage other USB-C devices they are plugged into. Only use it with care to not accidentally destroy other devices!

### USB 3.0/DisplayLink evdi drivers

In order to support some external USB-C Docks with external displays plugged-in, one may need [DisplayLink](DisplayLink.md) driver.
