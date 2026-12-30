---
title: "Bluetooth: Configuration"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Bluetooth#Configuration"
license: "GFDL-1.3-or-later"
categories: ["Bluetooth"]
revision: 887931
updated: "2026-10-15"
part_of: "Bluetooth.md"
---

# Bluetooth: Configuration

## Default transport 3.0 vs 5.x (low energy)

To force Bluetooth controller to use older Bluetooth transport protocol (e.g. because its simpler to setup dual boot pairing for 3.0 device, than for 5.x BLE device), set `ControllerMode=bredr` in `/etc/bluetooth/main.conf` in the `[General]` section:

`/etc/bluetooth/main.conf`
```
[General]
ControllerMode=bredr
```

Default value is `ControllerMode=dual` i.e. both BR/EDR and LE enabled.

## Default adapter power state

As of [bluez](https://archlinux.org/packages/?name=bluez) 5.65, BlueZ's default behavior is to power on all Bluetooth adapters when starting the service or resuming from suspend. [\[2\]](https://github.com/bluez/bluez/commit/180cf09933b2d8eb03972c8638063429fe5fece5)

If you would like the adapter to not be automatically enabled (e.g. on a portable device where you wish to save battery), set `AutoEnable=false` in `/etc/bluetooth/main.conf` in the `[Policy]` section:

`/etc/bluetooth/main.conf`
```
[Policy]
AutoEnable=false
```

The adapter can still be turned on manually by running `power on` as described in [#Pairing](pairing.md).

## Discoverable on startup

If the device should always be visible and directly connectable:

`/etc/bluetooth/main.conf`
```
[General]
DiscoverableTimeout = 0
```

## Wake from suspend

To allow Bluetooth keyboards, mice, etc. to wake the system from suspend. First, check the bios settings and make sure that wake from USB is not disabled. In many cases, Bluetooth from the motherboard is a USB device.

Add a new udev rule for Bluetooth adapter(s) ([USB Wireless Controller Base Class](https://www.usb.org/defined-class-codes#anchor_BaseClassE0h), Bluetooth Programming Interface Protocol) to enable wake from suspend:

`/etc/udev/rules.d/91-bluetooth-wakeup.rules`
```
ACTION=="add", SUBSYSTEM=="usb", DRIVERS=="usb", \
    ATTR{bDeviceClass}=="e0", \
    ATTR{bDeviceProtocol}=="01", \
    ATTR{bDeviceSubClass}=="01", \
ATTR{power/wakeup}="enabled"
```

To automatically re-configure your Bluetooth keyboard after wakeups to e.g. have a different keymap or key press repeat rate (for details, see [Xorg/Keyboard configuration#Adjusting typematic delay and rate](../Xorg/Keyboard_configuration.md#adjusting-typematic-delay-and-rate) and [xmodmap](../Xmodmap.md)), create an [executable](../Help/Reading.md#make-executable) script:

`configure_keyboard.sh`
```
#!/bin/sh
export DISPLAY=:0
xset r rate 220 30
xmodmap /your/path/to/.Xmodmap
```

Then create an additional udev rule like above:

`/etc/udev/rules.d/92-keyboard-reconfiguration-wakeup.rules`
```
ACTION=="add", SUBSYSTEM=="usb", DRIVERS=="usb", \
    ATTR{bDeviceClass}=="e0", \
    ATTR{bDeviceProtocol}=="01", \
    ATTR{bDeviceSubClass}=="01" \
RUN+="/your/path/to/configure_keyboard.sh"
```

## Enabling experimental features

The Bluez stack keeps new, potentially buggy features behind the D-Bus experimental and kernel experimental options. The functionality included under these varies over time, as experimental features are determined to be stable and no longer require the option (as an example: enabling D-Bus experimental interfaces currently allows to report battery level for old headsets). To enable these, uncomment the corresponding line in the configuration:

`/etc/bluetooth/main.conf`
```
...

# Enables D-Bus experimental interfaces
# Possible values: true or false
Experimental = true

# Enables kernel experimental features, alternatively a list of UUIDs
# can be given.
# Possible values: true,false,<UUID List>
# Possible UUIDS:
...
# Defaults to false.
KernelExperimental = true
```

Alternatively, you can [edit](../Systemd.md#editing-provided-units) the `bluetooth.service` to add the `--experimental` or `--kernel` flag, like this [drop-in file](../Systemd.md#drop-in-files):

`/etc/systemd/system/bluetooth.service.d/override.conf`
```
[Service]
ExecStart=
ExecStart=/usr/lib/bluetooth/bluetoothd --experimental
```

Either way, you must then [restart](../Help/Reading.md#control-of-systemd-units) the `bluetooth.service`.
