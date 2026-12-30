---
title: "Lenovo ThinkPad S440"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_ThinkPad_S440"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 831090
updated: "2025-04-05"
---

# Lenovo ThinkPad S440

> **This article or section is out of date.** **Reason:** This page is ancient. (Discuss in [Talk:Lenovo ThinkPad S440](https://wiki.archlinux.org/title/Talk:Lenovo_ThinkPad_S440))

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad |  | Yes |
| GPU (Intel) |  | Yes |
| GPU (ATi) |  | Yes |
| Webcam |  | Yes |
| Ethernet |  | Yes |
| Audio |  | Yes |
| Wireless |  | Yes |

## Touchpad

Install [xf86-input-synaptics](https://archlinux.org/packages/?name=xf86-input-synaptics) to get multi-touch gestures working.

## Keyboard backlight

Currently the `thinkpad_acpi` module does not support to turn the keyboard backlight on. But you can turn it off with:

```
# echo 0 > /sys/devices/platform/thinkpad_acpi/leds/tpacpi::thinklight/brightness
```

## Suspend

Works flawlessly with with [pm-utils](https://aur.archlinux.org/packages/pm-utils/) (AUR) or any DE integration. If resuming from suspend works once but not a second time, try disabling Intel's Anti-Theft module in BIOS (see [this kernel bug report](https://bugzilla.kernel.org/show_bug.cgi?id=11963)).
