---
title: "Gamepad: Tips and tricks"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Gamepad#Tips_and_tricks"
license: "GFDL-1.3-or-later"
aliases: ["Joy2key"]
categories: ["Input devices", "Gaming"]
revision: 887921
updated: "2026-10-15"
part_of: "Gamepad.md"
---

# Gamepad: Tips and tricks

## Gamepad over network

If you want to use your gamepad with another computer over a network, you can use [USB/IP](../USB/IP.md) or [netstick-git](https://aur.archlinux.org/packages/netstick-git/) (AUR) to do this.

## Measure controller polling rates and latencies via gamepadla-polling

*See also: [Mouse polling rate](../Mouse_polling_rate.md)*

Gamepadla hosts a crowdsourced database for controller-specific latency, and polling data.[\[8\]](https://gamepadla.com) The tool for making these reports reads evdev/hidraw events via pygame/SDL and it can be obtained from [gamepadla-polling](https://aur.archlinux.org/packages/gamepadla-polling/) (AUR).

## Overclock controller polling rates via usb_oc-dkms

[usb_oc-dkms](https://aur.archlinux.org/packages/usb_oc-dkms/) (AUR) can be used to override bInterval on controller's USB device endpoints, effectively overclocking their polling rates, if the device will allow itself to be polled at a higher rate and give the host more data.

Most notably popular devices like Sony DualSense can be overclocked (from 250 Hz to 1000 Hz, or partially to 8000 Hz).
