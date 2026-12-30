---
title: "Gamepad: Troubleshooting"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Gamepad#Troubleshooting"
license: "GFDL-1.3-or-later"
aliases: ["Joy2key"]
categories: ["Input devices", "Gaming"]
revision: 887921
updated: "2026-10-15"
part_of: "Gamepad.md"
---

# Gamepad: Troubleshooting

## Device permissions

Gamepad devices are affected by [udev rules](../Udev.md#allowing-regular-users-to-use-devices): unless they grant access to the device, it simply will not be readable by users. This section investigates the possibility of you already having a configuration file handling this.

Any gamepad device, regardless of whether it is over USB or Bluetooth, is handled by the ["input" subsystem of the kernel](https://docs.kernel.org/input/input_uapi.html), corresponding with `/dev/input`. It is also common for udev rules to target the ["hidraw" kernel module](https://docs.kernel.org/hid/hidraw.html). Combining these, we can understand udev's handling of these devices by inspecting the configuration shipped by packages:

```
$ grep --extended-regexp 'SUBSYSTEM=="input"|KERNEL=="hidraw' --recursive /usr/lib/udev/rules.d
```

Some examples of applications which ship noteworthy rules:

- [systemd](../Systemd.md)'s default rules set the group of all `input` devices to `input`, and the mode of joystick devices to `664` [\[9\]](https://github.com/systemd/systemd/blob/edfb4a474e5cbef6578a70aae7f08a0f435c6c6a/rules.d/50-udev-default.rules.in#L33).
- [Steam](../Steam.md) ships udev rules allowing access to a variety of controllers. See [this Steam discussion](https://steamcommunity.com/app/353370/discussions/2/1735465524711324558/) for further info about the contents of the rules.
- [Dolphin emulator](../Dolphin_emulator.md) ships udev rules allowing access to controllers it supports.

If your system does not already happen to have a udev rule for the device you want to use, you can either write one yourself or install the [game-devices-udev](https://aur.archlinux.org/packages/game-devices-udev/) (AUR) package and restart your computer.

> **Note:** It is possible to add a user to the `input` group in order to give them access to all devices. However, this is not recommended [\[10\]](https://github.com/systemd/systemd/issues/4288).

## Gamepad is not recognized by all programs

Some software, Steam for example, will only recognize the first gamepad it encounters. Due to a bug in the driver for Microsoft wireless periphery devices this can in fact be the bluetooth dongle. If you find you have a `/dev/input/js*` and `/dev/input/event*` belonging to you keyboard's bluetooth transceiver you can get automatically get rid of it by creating according udev rules:

`/etc/udev/rules.d/99-btcleanup.rules`
```
ACTION=="add", KERNEL=="js[0-9]*", SUBSYSTEM=="input", KERNELS=="...", ATTRS{bInterfaceSubClass}=="00", ATTRS{bInterfaceProtocol}=="00", ATTRS{bInterfaceNumber}=="02", RUN+="/usr/bin/rm /dev/input/js%n"
ACTION=="add", KERNEL=="event*", SUBSYSTEM=="input", KERNELS=="...", ATTRS{bInterfaceSubClass}=="00", ATTRS{bInterfaceProtocol}=="00", ATTRS{bInterfaceNumber}=="02", RUN+="/usr/bin/rm /dev/input/event%n"
```

Correct the `KERNELS=="..."` to match your device. The correct value can be found by running

```
# udevadm info -an /dev/input/js0
```

Assuming the device in question is `/dev/input/js0`. After you placed the rule reload the rules with

```
# udevadm control --reload
```

Then replug the device making you trouble. The joystick and event devices should be gone, although their number will still be reserved. But the files are out of the way.

## Application only supports Xbox 360 controllers

Some Windows games look for an Xbox 360 controller in particular, missing functionality (like vibration) or not working at all otherwise.

For a workaround, see [#Mimic Xbox 360 controller](configuration.md#mimic-xbox-360-controller).

## Steam Controller

### Steam Controller not pairing or recognized in games (including USB)

There are some unknown cases where the packaged udev rule for the Steam controller does not work ([FS#47330](https://bugs.archlinux.org/task/47330)). This can result in many issues, such as the Steam Controller behaving functionally in the desktop and in Steam, but failing to have any effect in games (including over USB controller connections). The most reliable workaround is to make the controller world readable. Copy the rule `/usr/lib/udev/rules.d/70-steam-controller.rules` to `/etc/udev/rules.d` with a later priority and change anything that says `MODE="0660"` to `MODE="0666"` e.g.

`/etc/udev/rules.d/99-steam-controller-perms.rules`
```
...
SUBSYSTEM=="usb", ATTRS{idVendor}=="28de", MODE="0666"
...
```

You may have to reboot in order for the change to take effect.

### Steam Controller makes a game crash or not recognized

If your Steam Controller is working well in Steam Big Picture mode, but not recognized by a game or the game starts crashing when you plug in the controller, this may be because of the native driver that has been added to the Linux kernel 4.18. Try to unload it, restart Steam and replug the controller.

The module name of the driver is `hid_steam`, so to unload it you may perform:

```
# rmmod hid_steam
```

If this module is not already loaded but the controller is still not recognized by games, refer to the previous section's udev rule solution in [#Steam Controller not pairing or recognized in games (including USB)](troubleshooting.md#steam-controller-not-pairing-or-recognized-in-games-including-usb).

## Xbox One Wireless Gamepad detected but no inputs recognized

### Different drivers

This can occur when using a third party Xbox One controller with the `xpad` or [#xboxdrv](specific-devices.md#xboxdrv) drivers. Try switching to [#xpadneo](specific-devices.md#xpadneo).

### ERTM

Xbox One S and Series controllers connect over standard Bluetooth HID and need no out-of-tree driver. Some Bluetooth adapters L2CAP Enhanced Retransmission Mode (ERTM) can corrupt the HID report descriptor transfer. The controller pairs and shows as connected, but it does not get recognised as an input device. It is not entirely certain why this occurs.

Example logs that could show in dmesg:

```
[10947.466400] hid-generic 0005:045E:02FD.002E: unbalanced collection at end of report description
[10947.466417] hid-generic 0005:045E:02FD.002E: probe with driver hid-generic failed with error -22
[10947.492254] microsoft 0005:045E:02FD.002E: unbalanced collection at end of report description
[10947.492262] microsoft 0005:045E:02FD.002E: parse failed
[10947.492265] microsoft 0005:045E:02FD.002E: probe with driver microsoft failed with error -22
```

One known fix is to disable ERTM at runtime, then unpairing and pairing again. The setting only affects new negotiations, so an existing connection will not recover:

```
echo Y | sudo tee /sys/module/bluetooth/parameters/disable_ertm
bluetoothctl remove <MAC>
```

Check the kernel logs again, it should show

```
[12774.498831] input: Xbox Wireless Controller as /devices/virtual/misc/uhid/0005:045E:02FD.002F/input/input69
[12774.498939] microsoft 0005:045E:02FD.002F: input,hidraw12: BLUETOOTH HID v9.03 Gamepad [Xbox Wireless Controller] on <mac address>
```

Make it permanent with `/etc/modprobe.d/bluetooth.conf` containing `options bluetooth disable_ertm=1`, and verify after reboot that /sys/module/bluetooth/parameters/disable_ertm reads Y. Note that this is a global setting applying to all BT devices, and that disable_ertm is an undocumented leftover development toggle with no stability guarantee.

Source: [Fix to pair Xbox One S Bluetooth controller on Ubuntu](https://gist.github.com/2E0PGS/0166ffec16b1d86acb4ebeea6871b54e)

## PlayStation 4 Controllers

### Controller not recognized when using Bluetooth

[Install](../Help/Reading.md#installation-of-packages) the [ds4drv](https://aur.archlinux.org/packages/ds4drv/) (AUR) package and run it with the hidraw (`ds4drv --hidraw`) backend parameter.

### Motion controls taking over joypad controls and/or causing unintended input with joypad controls

With certain cloud gaming applications such as Parsec and Shadow, the Dualshock 4 V1 and V2 motion controls can conflict with the joypad controls resulting in the joypad not working, and with certain input sensitive games, especially racing games, the motion controls can cause unintentional drift during joypad control gameplay.

This can be worked around by disabling the motion controls and the touchpad by adding the following udev rules:

`/etc/udev/rules.d/51-disable-DS3-and-DS4-motion-controls.rules`
```
SUBSYSTEM=="input", ATTRS{name}=="*Controller Motion Sensors", RUN+="/bin/rm %E{DEVNAME}", ENV{ID_INPUT_JOYSTICK}=""
SUBSYSTEM=="input", ATTRS{name}=="*Controller Touchpad", RUN+="/bin/rm %E{DEVNAME}", ENV{ID_INPUT_JOYSTICK}=""
```

Then [reload the rules](../Udev.md#loading-new-rules) or reboot: these rules should work in both USB and Bluetooth mode.

## Multi-mode wired gamepads

Some gamepads have 3 modes when wired: Switch, Xbox 360/Windows, Android.

And they also do not have hotkeys to switch between them when connected *wired*.

### ZD O+ Excellence

The gamepad defaults to Switch mode and falls back to XInput. The gamepad inputs are not handled properly in this mode. The rest of the rebinds you can make, e.g. keyboard and mouse inputs all seem to work properly in XInput mode by default.

#### DirectInput

This can be fixed by switching to DirectInput mode every time you use it, but that is annoying and does not work for some HTML5 games.

#### udev

Add the following udev rule and it will be handled as an Xbox 360 controller using xpad:

`/etc/udev/rules.d/99-zdO-xinput.rules`
```
ACTION=="add", ATTRS{idVendor}=="11c0", ATTRS{idProduct}=="5505", RUN+="/sbin/modprobe xpad", RUN+="/bin/sh -c 'echo 11c0 5505 > /sys/bus/usb/drivers/xpad/new_id'"
```

[Reload your udev rules](../Udev.md#loading-new-rules).

Then replug your gamepad.

### ShanWan

When you connect this gamepad to Windows, it is in Xbox 360 Controller mode.

But when you connect such gamepad to Linux, it enters the fallback mode (which happens to be the Android mode), which has a worse polling rate (100 Hz), the Home button acting as `XF86Home`; doesn't expose vibration, gyroscope, and accelerometer; doesn't support *xboxdrv* without `--evdev`; and identifies itself as e.g. "SHANWAN Android Gamepad" which is not liked by some games (though for SDL2 apps you can set a name in `SDL_GAMECONTROLLERCONFIG`).

Different ShanWan hardware revisions expose different initial USB IDs. Some identify themselves as a Nintendo Switch Pro Controller (`057e:2009`), while others identify as an Xbox 360 Controller (`045e:028e`). The appropriate `usbcore.quirks` entry depends on the revision.

During USB enumeration, Linux first successfully reads the device descriptor. It then requests the configuration descriptor in two stages: first the 9-byte descriptor header to determine `wTotalLength`, and then the complete configuration descriptor.

Some ShanWan firmware incorrectly responds to the initial 9-byte request by sending the entire descriptor instead. This violates the USB specification and causes the host controller to report a protocol error (typically `-71`/`EPROTO`, sometimes `-32` depending on the host controller).

After the enumeration fails and the port is reset, the controller firmware automatically reconnects in its fallback Android HID mode, which lacks Xbox-compatible functionality such as force feedback and has a lower polling rate.

In `dmesg` this looks like:

```
usb 1-5.3: new full-speed USB device number 37 using xhci_hcd
usb 1-5.3: unable to read config index 0 descriptor/start: -32
usb 1-5.3: chopping to 0 config(s)
usb 1-5.3: can't read configurations, error -32
usb 1-5.3: new full-speed USB device number 38 using xhci_hcd
usb 1-5.3: New USB device found, idVendor=0079, idProduct=181c, bcdDevice= 1.00
usb 1-5.3: New USB device strings: Mfr=1, Product=2, SerialNumber=0
usb 1-5.3: Product: Android Gamepad
usb 1-5.3: Manufacturer: SHANWAN
```

Notice that the "USB Device number" gets increased after the failure. For some USB hubs the error code is `-32` (EPIPE: broken pipe), for others it is `-71` (EPROTO: protocol error).

This error can be fixed by setting a quirk in `usbcore` module (not `usbhid`) for Switch controller's USB ID:

```
# If you have already *manually* set quirks for other devices,
# then do not forget to include them in the two commands below ↓
echo -n "057e:2009:ik" | sudo tee /sys/module/usbcore/parameters/quirks
```

```
# Optionally constant polling mode:
sudo modprobe -r usbhid ; sleep 4 ; sudo modprobe -v usbhid "quirks=0x057e:0x2009:0x400"
```

Some ShanWan Xbox-compatible variants instead require:

```
echo -n "045e:028e:gi" | sudo tee /sys/module/usbcore/parameters/quirks
```

`ik` are 2 flags ([List of all flags](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/7/html/7.7_release_notes/kernel_parameters_changes)).

The flag `i` means "allow bad descriptors".

And the flag `k` means "disable LPM" (link power management). It is specified in the command because it often helps devices of other types. This flag might do nothing because not all USB controllers even have LPM. You can try without `k` aftewards.

You could also try the flag `g` ("200 ms pause after reading the descriptors") because it often helps devices of other types, but at least in the case of iPEGA PG-SW038C (a $10 gamepad) flag `g` causes it infinitely reconnect.

Note that once the gamepad downgrades to the fallback mode, it will never change its mode until you reconnect it. Even `echo 0 then 1 > %sysfsGamepadDir%/authorized` doesn't work. And that's why passing the gamepad to a Windows VM would not help; `usbcore` inits USB devices before passing them to a VM.

---

After reconnecting, verify that the controller remains in its initial mode instead of falling back to Android mode. For the Switch variant, lsusb should report `057e:2009`. For the Xbox variant, it should report `045e:028e`. If that's true, then you can make this quirk permanent by add this option to GRUB:

`usbcore.quirks="057e:2009:ik"`

along with (optionally) `usbhid.quirks="0x057e:0x2009:0x400"` which stops the pointless blinking of LEDs when the gamepad is unused.

For ShanWan variants that initially enumerate as an Xbox 360 Controller instead, use:

`usbcore.quirks="045e:028e:gi"`

Now that your gamepad is in Switch mode, you will run into a problem of SDL2 deciding to become a user-space driver (for this it uses [libusb](https://archlinux.org/packages/?name=libusb), just like *xboxdrv*), which causes any SDL2 game to claim the whole gamepad (that is: `/dev/input/*` and `/dev/hidraw*` disappear, yet it is still possible to play this launched game with the gamepad), so you cannot use the gamepad in multiple apps anymore.

This can be fixed by adding

```
SDL_HIDAPI_DISABLE_LIBUSB=1
```

into `/etc/environment`, and rebooting.

If you have [joycond-git](https://aur.archlinux.org/packages/joycond-git/) (AUR), then delete it, because it is useless for such Switch-like gamepads, moreover `joycond` has a `udev` rule that disallows Steam to provide its own user-space driver.

Unlike SDL2 (when it uses `/dev/hidraw*` which is its preferred way in 2023), `xboxdrv` and `/dev/input/*` provide incorrect values for the right stick's X axis (it is always ≤0). Probably a bug in `hid-nintendo` or something. For this reason `xboxdrv` is unusable in most games when in Switch mode.

You can test your gyroscope and accelerometer by launching [antimicrox](https://archlinux.org/packages/?name=antimicrox). They are not available in other gamepad modes when connected wired because their values are sent *mixed* with other event data (RX/RY/etc) in a special format that is not fully compatible with `xpad` and `hid-generic`.

If you see in `dmesg` that `hid-generic` is used by your gamepad, then it is probably because you have built Linux kernel with your own config without `hid-nintendo`. Unfortuately, Switch mode + `hid-generic` is as useless as the fallback mode (even no vibration).

#### Xbox 360 Controller mode

After having completed everything above (i.e. 1-2 quirks, 1 envvar),

add

```
blacklist hid_nintendo
```

into `/etc/modprobe.d/blacklist.conf`

then run `sudo mkinitcpio -P` to rebuild `/boot/initramfs*` (kernel reads `/etc/modprobe.d/` only from its own initramfs, not your rootfs)

Now create the following file:

`/etc/udev/rules.d/10-disallow-generic-driver-for-switch.rules`
```
# If
# 1. a gamepad is multi-mode (Switch, X360, PC) and defaults to USB ID 057e:2009
# AND at the same time
# 2. `hid-nintendo` module cannot be loaded (blacklisted or not compiled)
# AND at the same time
# 3. there is already a launched game that immediately grabs a gamepad,
#
# Then when you connect such gamepad, it will stay in "Switch Pro" mode,
# but using the fallback `hid-generic` module
# which would result in no vibration/etc
# despite still being listed as a "Switch Pro Controller".

# But by notifying the gamepad that we abandon to use it as an HID,
# it automatically downgrades to "Xbox 360 Controller" mode,
# which causes vibration and `xboxdrv` to work.
SUBSYSTEM=="hid", DRIVER=="hid-generic", ATTRS{idVendor}=="057e", ATTRS{idProduct}=="2009", RUN="/bin/sh -c 'echo $id:1.0 > /sys/bus/usb/drivers/usbhid/unbind'"
```

then run `sudo udevadm control --reload-rules && sudo udevadm trigger`

Since you probably do not want to reboot, run `sudo modprobe -r hid_nintendo`

From now on, to switch ("downgrade") from Switch mode to Xbox 360 mode, just run `sudo modprobe -r hid_nintendo` (you do not even need to reconnect it). Within 2 seconds you will have `045e:028e Microsoft Corp. Xbox360 Controller` in `lsusb`

And if you want to switch vice versa:

1. `sudo modprobe hid_nintendo` (even though it is blacklisted, this command still works because blacklisting just means "do not load this module *automatically*").
2. Reconnect.

##### Alternative rootless solution

If you do not have root access, then:

1. Power off your PC (not just suspend)
2. Reconnect your gamepad.
3. Power the PC on.
4. UEFI (just like non-virtualized Windows) automatically and successfully initializes the gamepad (even if it is connected through a USB hub in your monitor) despite the invalid descriptors.
5. The gamepad receives info from UEFI (or maybe GRUB) that it is no longer needed as an HID, which causes it to switch ("downgrade") to Xbox 360 Controller mode. Switching between modes is done this way: the gamepad disconnects, then connects under a different USB ID.
6. You can even suspend (without turning off the monitor if that's what it is connected to) and then wake-up the PC, and it will still be in Xbox 360 Controller mode. But if you reconnect the gamepad, it will be in the fallback mode, so you will have to follow the instruction again.

## USB debugging

You will probably not need to know this, but this USB ID (`057e:2009`) was discovered by USB debugging:

```
# Allow debugging of the kernel:
sudo ls /sys/kernel/debug/usb >/dev/null 2>&1 || sudo mount -t debugfs none_debugfs /sys/kernel/debug
# Load the module that allows sniffing of the traffic of USB buses:
sudo modprobe usbmon
# We need only connection events, and in these events
# we need only a USB ID which is in the pre-pre-last column:
sudo /bin/grep --line-buffered -Po '(?<=0 0 18 = .{18}).{8}' /sys/kernel/debug/usb/usbmon/99999u | /bin/sed -E 's/([0-9a-f]{2})([0-9a-f]{2})([0-9a-f]{2})([0-9a-f]{2})/\2\1:\4\3/'
```

where `99999` must be replaced with the USB Bus number that your gamepad uses, e.g. `1` (without leading zeroes). It can be found by running `lsusb`.

If nothing helped and your gamepad still works in full capacity only in Windows, you can catch USB messages while in Windows, and then replay them while in Linux. See [usbrply](https://github.com/JohnDMcMaster/usbrply). For this, Windows must not be in a virtual machine because Linux kernel's `usbcore` initializes a USB device before passing it to a virtual machine. This could be avoided by buying a PCIe USB controller and passing it through (External USB hubs cannot be passed through). Or you can pass-through your motherboard's own USB controller if it is in a IOMMU group without devices important for you:

| Script which lists IOMMU groups |
|---|
| `list-iommu-groups.sh`<br>```<br>#!/bin/bash<br>shopt -s nullglob<br>for g in $(find /sys/kernel/iommu_groups/* -maxdepth 0 -type d \| sort -V); do<br>  echo "IOMMU Group ${g##*/}:"<br>  for d in $g/devices/*; do<br>      echo -e "\t$(lspci -nns ${d##*/})"<br>  done;<br>done;<br>``` |
