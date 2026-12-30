---
title: "XWiimote"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/XWiimote"
license: "GFDL-1.3-or-later"
categories: ["Input devices"]
revision: 859401
updated: "2025-12-31"
---

# XWiimote

This article is about the Nintendo Wii Remote Linux kernel driver. This driver is part of upstream Linux since version 3.1. It is an easy to use drop-in replacement for the older user-space drivers like [cwiid](Wiimote.md#cwiid). You can use your Wii Remote for all purposes with this driver, for instance as an [X](Xorg.md) input device or joystick controller for your Linux games.

> **Note:** The XWiimote tools are still experimental. Connecting and managing your Wii Remote works well and there is a driver to use the Wii Remote as X11 input, but extended features may still be missing.

## Prerequisites

- [Bluetooth](Bluetooth.md)
- [xwiimote](https://aur.archlinux.org/packages/xwiimote/) (AUR)
- xwiimote kernel driver
- Wii Remote hardware

The most important software required is [Bluetooth](Bluetooth.md), please make sure you have read the wiki page about it and you have configured it before proceeding.

The user-space utilities are available as the [xwiimote](https://aur.archlinux.org/packages/xwiimote/) (AUR) package.

The kernel driver (module `hid-wiimote`) is part of upstream Linux since version 3.1 and it is ever since already included in Arch Linux kernel. However, the module could need to be loaded:

```
# modprobe hid-wiimote
```

Lastly you will need a Wii Remote, this can include (although, are not required) the Nunchuk and Classic Controller attachments.

### hid-wiimote kernel module

If you are using a custom kernel, you can enable the `hid-wiimote` module with `CONFIG_HID_WIIMOTE` and the dependencies `CONFIG_INPUT_FF_MEMLESS`, `CONFIG_LEDS_CLASS`, `CONFIG_POWER_SUPPLY` and `CONFIG_BT_HIDP` embedded in your kernel or as modules, previously loaded. Starting with kernel version 3.3, there is an additional configuration option `CONFIG_HID_WIIMOTE_EXT` which is enabled by default. It controls whether wiimote extensions like Nunchuck and Classic Controller should be supported.

## Connect the Wii Remote

You can connect to your Wii Remote like any other Bluetooth device. See [Bluetooth](Bluetooth.md) for information on pairing Bluetooth devices. The Wii Remote does not need special handling anymore. The BlueZ wiimote plugin handles all peculiarities in the background for you.

The Wii Remote can be put into discoverable mode by pressing the red sync-button behind the battery cover on the back. The Wii Remote will stay in discoverable mode for 20s. You can also hold the 1+2 buttons to put the Wii Remote into discoverable state. However, the first method works more reliably!

If you are asked for PIN input while bonding the devices, then your BlueZ bluetoothd daemon does not include the wiimote plugin. See [#BlueZ does not include the wiimote plugin](XWiimote.md#bluez-does-not-include-the-wiimote-plugin) for more information. If this does not help, you can still connect to your Wiimote without pairing/bonding (i.e. not using authentication with a PIN). This should work with any BlueZ version. See [#Cannot connect Wiimote](XWiimote.md#cannot-connect-wiimote) if you still cannot connect your Wiimote.

## Device Handling

If your Wii Remote is connected, it will appear with several input devices inside `/dev/input/eventX`. You can list all Wii Remotes with:

```
$ ls /sys/bus/hid/devices
```

Then you can get additional device details with:

```
$ ls /sys/bus/hid/devices/<devid>/
```

The default mapping for the input-keys of the Wii Remotes are not very useful. User-space applications exist that re-map the Wii Remote input to more useful keys/actions [\[1\]](https://github.com/dvdhrm/xwiimote) - available with [xwiimote](https://aur.archlinux.org/packages/xwiimote/) (AUR). If you installed this package you can test your connected Wii Remotes with the `xwiishow` tool:

This will list all connected Wii Remotes:

```
$ xwiishow list
```

If this shows a path to a Wii Remote (lets say `/sys/bus/hid/devices/<did>`) then you can test the device with:

```
$ xwiishow /sys/bus/hid/devices/<did>
```

Or use the index of the listed device:

```
$ xwiishow 1
```

This will display a picture of the Wii Remote and notify you if buttons are pressed. You can use the `'r'` key to enable/disable the rumble motor. Press `'q'` to quit the application. You might need to be root to use these tools.

If the Wii Remote is showing button presses in the `xwiishow` tool but not registering otherwise, it is likely you need to add your user to the `input` group.

```
# usermod -aG input username
```

### X.Org Input Driver

There is an X.Org input driver [\[2\]](https://github.com/dvdhrm/xf86-input-xwiimote) available with [xf86-input-xwiimote-git](https://aur.archlinux.org/packages/xf86-input-xwiimote-git/) (AUR) which automatically provides an input device to your X clients. Install it and read the related man-page for more information:

```
$ man xorg-xwiimote
```

### Infrared Sources

The Wii Remote includes an infrared camera. To use this camera as a pointer input device, you need an IR-rack as an infrared source. Possible infrared sources are:

- Nintendo Wii Sensor Bar
- Wireless sensor bar - check eBay!
- Small candles (should have about 30cm distance)
- Home made sensor bar ([\[3\]](https://doctabu.livejournal.com/64758.html))

> **Note:** xf86-input-xwiimote has support for mouse-emulation via IR using the `Option "MotionSource" "ir"` together with `Option "MapIRA" "left-button"` etc. as in
>
> Section "InputClass"
> ```
>    Identifier "Nintendo Wii Remote"
>    MatchProduct "Nintendo Wii Remote"
>    MatchDevicePath "/dev/input/event*"
>    Option "MotionSource" "ir"
>    Option "MapIRA" "left-button"
>    Option "MapIRB" "right-button"
>    Option "Ignore" "off"
>    Driver "xwiimote"
> ```
>
> EndSection

There is currently no user-space application that enables mouse-emulation with the IR-sensor. If you need that, you should consider using the no longer supported [cwiid](Wiimote.md) approach. However, the xwiimote tools are under heavy development and will soon support IR mouse-emulation, too.

## Troubleshooting

### The input mapping is very weird

The default mapping maps the Wii Remote keys to the key-constants which resemble the Wii Remote's buttons best. This mapping is quite useless by default. To get better mappings, use the [xwiimote userspace tools](XWiimote.md#device-handling). Installing [xwiimote](https://aur.archlinux.org/packages/xwiimote/) (AUR) will add an [Xorg configuration file](https://github.com/dvdhrm/xwiimote/blob/master/res/50-xorg-fix-xwiimote.conf) that disables the default mapping.

### BlueZ does not include the wiimote plugin

Upstream BlueZ includes the *optional* wiimote plugin since version 4.96. However, it must be enabled explicitly with `--enable-wiimote` during compilation. The Arch Linux package includes the wiimote plugin since [bluez](https://archlinux.org/packages/?name=bluez) 4.96-3. If you are unsure whether your package includes the wiimote plugin, use

```
$ grep wiimote /usr/lib/bluetooth/bluetoothd
```

This should say:

```
grep: /usr/lib/bluetooth/bluetoothd: binary file matches
```

If this matches, then your BlueZ includes the wiimote plugin and no more user-interaction is needed. If this does not match, you need to enable it yourself or work without it. If you do not want to compile your own *bluez* package, then you can use the Wiimote without this plugin by connecting without pairing/bonding. For instance, when using [Blueman](Blueman.md) or [gnome-bluetooth](https://aur.archlinux.org/packages/gnome-bluetooth/) (AUR) you need to select *Proceed without pairing* when adding a new device.

If you want to compile the module on your own, then add `--enable-wiimote` to your configure flags and proceed as usual. See the [bluez PKGBUILD](https://gitlab.archlinux.org/archlinux/packaging/packages/bluez/-/blob/main/PKGBUILD) for further information.

### Cannot connect Wiimote

The BlueZ packages includes a special wiimote plugin since version `4.96` which handles all Wii Remote peculiarities for you. If you cannot pair your Wii Remote like any other device, then you should try connecting without pairing/bonding (i.e. not using authentication with a PIN). If you attempted to connect the device before configuring BlueZ and hid_wiimote correctly then you may need to remove the bluetooth device and start the connection process again. If this still does not work, please report your issue to the upstream developers at [XWiimote@GitHub](https://www.github.com/dvdhrm/xwiimote/issues).

Please always use the red sync-button behind the battery cover on the back of the Wii Remote for troubleshooting. This works more reliably than holding the 1+2 buttons.

The Auto-Reconnect feature allows the Wii Remote to reconnect to its last connected host when a key is pressed. This means you do not need to connect your Wii Remote manually each time. However, the Auto-Reconnect feature only works if you paired your Wii-Remote. Connecting without the wiimote plugin will not enable Auto-Reconnect.

### Cannot use Wiimote in Dolphin-emu after pairing with xwiimote

[Dolphin](Dolphin_emulator.md) uses its own driver so pressing the resync button on the Wiimote while dolphin is running should resync the Wiimote to Dolphin instead of the xwiimote.

### My Wii Remote is still not working

The XWiimote software stack is actively developed. Please report your problems at [XWiimote@GitHub](https://www.github.com/dvdhrm/xwiimote/issues).

There are also other projects which provide Wii Remote support for linux. See the [Wii Remote article](Wiimote.md) for the cwiid project.

### Wiimote keeps blinking after connecting it

Add `ClassicBondedOnly=false` to `/etc/bluetooth/input.conf`

See [this issue](https://github.com/xwiimote/xwiimote/issues/109) for more information

## See also

- [Wiimote](Wiimote.md): Cwiid: An older software stack for linux which provides partial Wii Remote support
- [\[4\]](https://dvdhrm.wordpress.com/2012/02/26/xf86-input-xwiimote-0-2/): Developer blog about Wii Remotes
