---
title: "Wiimote"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Wiimote"
license: "GFDL-1.3-or-later"
categories: ["Input devices"]
revision: 853330
updated: "2025-11-17"
---

# Wiimote

This article will go through the basic steps required to have a working [Wiimote](https://en.wikipedia.org/wiki/Wii_Remote) in Linux for general use. It will not go into much detail for some steps as there are many guides already written for some parts already.

## Prerequisites

- Bluetooth
- A Wii Remote

Wiimotes connect via [Bluetooth](Bluetooth.md). This must already be configured and running without the help of this guide. You will need a Wiimote, this can include (although are not required) the Nunchuk and Classic Control attachments.

Once a Wiimote is connected via Bluetooth, the device should start working, as the kernel driver for the Wiimote is in Linux since version 3.1 and the [bluez](https://archlinux.org/packages/?name=bluez) package in Arch Linux includes the required wiimote plugin.

## Connect the Wiimote

See [XWiimote#Connect the Wii Remote](XWiimote.md#connect-the-wii-remote).

## Infrared sources

Possible infrared sources are

- Nintendo Wii Sensor Bar
- Wireless sensor bar - check eBay!
- Normal light bulbs
- Small candles (should have about 30cm distance)
- Home made sensor bar ([\[1\]](https://doctabu.livejournal.com/64758.html))

## Input device

### X11

XWiimote provides an X11 input driver for using a Wiimote as a desktop input device. See [XWiimote#X.Org Input Driver](XWiimote.md#xorg-input-driver) for details.

### cwiid

> **Note:** This approach is based on software which is no longer developed upstream. You should use the Linux kernel driver and `uinput` or [XWiimote](XWiimote.md) instead.

The Wiimote can act as a regular input device like a mouse using [wminput(1)](https://manpages.debian.org/latest/wminput/wminput.1.en.html) from the [cwiid](https://aur.archlinux.org/packages/cwiid/) (AUR) package. This package contains a userspace driver, libraries, and programs required for basic use of the Wiimote.

First you need to make sure to load the `uinput` module:

```
# modprobe uinput
```

You should have a device in `/dev/uinput` now. For permanent use, [add uinput to MODULES in mkinitcpio.conf](Wiimote.md#unable-to-open-uinput).

*cwiid* should allow you to scan for your Wiimote now. Run the following command and press the `1` and `2` buttons on your Wiimote:

`$ bluetoothctl scan on`
```
Scanning ...
       MAC_address       Nintendo RVL-CNT-01
```

Once your Wiimote has been detected you can test if it is working by running [wmgui(1)](https://manpages.debian.org/latest/wmgui/wmgui.1.en.html) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2025-11-17—HTTP 404\] and testing out various buttons and sensors through that interface.

If you have *no infrared source*, simply run:

```
$ wminput -w
```

You can control your pointer now by tilting your Wiimote forward, backward or to the sides.

If you *have an infrared source*, run:

```
$ wminput -c ir_ptr -w
```

#### Configuration

The default configuration files are in `/etc/cwiid/wminput/`. They are a good starting point for your customized settings in `~/.cwiid/wminput` or `/usr/local/etc/cwiid/wminput`. The general syntax is:

```
Wiimote_button = keyboard_key
```

All possible values for `Wiimote_button` can be found in [cwiid/wminput.list](https://github.com/abstrakraft/cwiid/blob/master/doc/wminput.list). The possible values for `keyboard_key` are [keycodes](Keyboard_input.md) in [/usr/include/linux/input-event-codes.h](https://github.com/torvalds/linux/blob/master/include/uapi/linux/input-event-codes.h).

#### Unable to open uinput

If *wminput* gives this error, leaving you unable to use the Wiimote, create a [udev rule](Udev.md#introduction-to-udev-rules) with the following contents [\[2\]](https://bbs.archlinux.org/viewtopic.php?pid=821783#p821783):

```
KERNEL=="uinput", GROUP="wheel", MODE="0660"
```

Reboot the system afterwards. See also [wminput(1) § DESCRIPTION](https://manpages.debian.org/latest/wminput/wminput.1.en.html#DESCRIPTION) regarding *udev* rules for `uinput`.

Alternatively, add `uinput` to the [MODULES](Mkinitcpio.md#modules) array in [mkinitcpio.conf](Mkinitcpio.md#configuration):

```
MODULES=(uinput ...)
```

[Regenerate the initramfs](Mkinitcpio.md#image-creation-and-activation) and reboot the system afterwards.

## See also

- [XWiimote](XWiimote.md)
