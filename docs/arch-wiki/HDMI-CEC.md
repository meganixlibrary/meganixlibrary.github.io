---
title: "HDMI-CEC"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/HDMI-CEC"
license: "GFDL-1.3-or-later"
categories: ["Display control"]
revision: 871785
updated: "2026-04-21"
---

# HDMI-CEC

[High-Definition Multimedia Interface - Consumer Electronics Control](https://en.wikipedia.org/wiki/Consumer_Electronics_Control) is an additional low-speed (50 B/s) bus in the HDMI connection that a "network" of HDMI devices can use to communicate with each other. It allows HDMI devices to notify each other that they should be turning on or off, that the TV has switched input or that a remote control button is being pressed, among other things. In PC setups it is usually encountered in an HTPC (home-theater PC) setup.

For a variety of reasons almost no PC GPU has hardware support for CEC. Video game consoles and set-top boxes usually have to include an external chipset to drive the CEC pin. While there are devices with native CEC support (such as the VideoCore GPU found on a Raspberry Pi), most hardware configurations need additional hardware.

## Features

The main purpose of CEC is to grant a television insight and control over the state of the devices plugged into it. As such, it is split into a dozen of "features" that each target specific use cases, and which devices can opt to support or not based on their role as initiator/follower, their capabilities, as well as user configuration.

The standardized features are:

- **One Touch Play**: Lets a device signal that it wishes to immediately become the active source, which can automatically turn on the TV
- **Routing Control**: Allows the TV to control HDMI switches and lets devices check what source is currently active
- **Remote Control Passthrough**: Lets devices send remote control signals to each other, usually from the TV to the active source
- **Deck Control**: To control a movie/music player and query its playback status
- **Standby/System Standby**: Lets a device request that another specific device be turned off, or broadcast that all devices on the system should now turn off.
- **Power Status**: Lets devices be probed to see if they are in standby mode or turned on, or if they are in the process of turning on.
- **System Audio Control**: Grants control of an AV receiver connected over the TV's Audio Return Channel, allowing the volume to be changed and the receiver to be turned on or off.
- **Tuner Control**: Lets any device step through the list of TV channels known to a tuner device and query information on the active channel, like the channel number for analog TV or DVB/ATSC/ARIB transport stream information for digital TV
- **One Touch Record**: Enables a recorder to query what channel the TV is currently showing so that said recorder can tune to the same channel and begin recording, or know that it should record itself or a downstream device if it already is the currently active HDMI source
- **Timer Programming**: Allows a TV to configure a timer on a recorder to start recording a given source at a specific time
- **OSD display**: Allows a device to print a message on the TV, between 1 and 13 ASCII characters long
- **Dynamic Auto Lipsync**: Allows a TV to broadcast changes in presentation latency to the audio sink, which a source that has its own speakers (like a PC) can use for latency compensation with the image

> **Tip:** Not listed: Device Menu Control (deprecated in CEC 2.0), OSD name transfer (handled by cec-ctl), System information, Vendor-specific command (no standardized messages), Audio Rate Control (TV-AV only), Audio Return Channel Control (TV-AV only)

For a device like a PC, the most useful one among these is going to be **Remote Control Passthrough**. **System Standby** may be useful for HTPCs, but would be of questionable use on more general-purpose machines, which are not usually expected to go to sleep when the screen turns off. **Routing Control** could be used to wake up the system when the TV attempts to display that input, provided the connected PC has a way to listen to CEC traffic while suspended. **System Audio Control** would be convenient for some HDMI sound outputs, but does not currently work as a mean of volume control with either [PipeWire](PipeWire.md) or [PulseAudio](PulseAudio.md).

## Hardware setup

The Linux [Kernel](Kernel.md) already has a built-in subsystem to automatically respond to queries and handle CEC events, but the hardware may need to be configured first in order to work.

### Native CEC

Native CEC is [mostly encountered](https://docs.kernel.org/admin-guide/media/cec.html#supported-hardware-in-mainline) in ARM devices. In x86 world the easiest option is [tunneling over DisplayPort](HDMI-CEC.md#tunneling-over-displayport), otherwise only some [Chrome OS](Chrome_OS_devices.md) devices and [SECO](https://www.seco.com) [UDOO](https://www.udoo.org) single-board computers offer CEC.

### Tunneling over DisplayPort

> **Note:** This is confirmed to work with at least the [i915, xe](Intel_graphics.md), [nouveau](Nouveau.md) and [AMDGPU](AMDGPU.md) drivers.

The DisplayPort 1.3 standard (introduced in 2014) allows DisplayPort-to-HDMI adapters to use the auxiliary channel to forward CEC signals both ways. This is the sort of feature that adapters do not usually support unless mentioned, and is not commonly found, but it can counter-intuitively be cheaper and easier to use CEC tunneling over DisplayPort than a USB-CEC adapter. The kernel documentation page for the CEC submodule has [a list of adapters](https://docs.kernel.org/admin-guide/media/cec.html#displayport-to-hdmi-adapters-with-working-cec) which have been confirmed to work.

The list is not exhaustive, however, and it is often more useful to know the name of the chipset being used by the adapter than the model of the adapter itself. For instance, the [Framework](Framework_Laptop_13.md) HDMI module card is not explicitly advertised as supporting HDMI-CEC, but the [Parade PS186 chipset](https://www.paradetech.com/products/ps186/) inside of it does, and the card itself is detected by cec-ctl and works as expected. On the other hand, the [Synaptics "Spyder" VMM7100](https://www.connect.synaptics.com/spyder) which is used by several DisplayPort-to-HDMI-2.1 adapters like the Club3D CAC-1088, only does signal processing and seemingly does not support CEC-over-AUX. This is unlike the Club3D CAC-1080, a very similar HDMI 2.0 adapter based on the [Megachips MCDP2900 chipset](https://web.archive.org/web/20220819081839/https://hd-plc.megachips.com/mcdp2900-displayport1-4-to-hdmi2-0-converter/), which \*does\* support CEC.

### CEC adapter

> **Note:** If you are looking to use HDMI-CEC with [Kodi](Kodi.md), know that it has [built-in support for both Pulse-Eight and Raspberry Pi modes of CEC control](Kodi.md#hdmi-cec) and is incompatible with the following configuration.

#### PulseEight USB adapter

The [PulseEight USB-CEC adapter](https://www.pulse-eight.com/p/104/usb-hdmi-cec-adapter) works by passively extending all the pins of the HDMI connector on from the "PC side" connector to the "TV side" connector, save for the CEC pin, which is intercepted. The data going through that pin is instead exposed over a USB serial interface to let a PC control and monitor CEC traffic. The [serial device](Serial_input_device_to_kernel_input.md) needs to have its line discipline (a flag to signal to the kernel that a TTY is of a specific known type and requires a driver to work) configured manually before the kernel takes over and acknowledges it as a CEC adapter. This cannot be done automatically [due to limitations around serial device APIs](https://lwn.net/Articles/700489/), so it is currently best achieved with a [udev rule](Udev.md#introduction-to-udev-rules) paired with a [systemd unit](Systemd.md) (as udev rules cannot launch long-running or forking processes) to run `inputattach --pulse8-cec ...` when the device is plugged.

This serial interface appears as device node `/dev/ttyACMX`, and the *inputattach* utility is needed to set the line discipline and let the kernel drivers take over to create the `/dev/cecX` device that will be needed later. This requires the [linuxconsole](https://archlinux.org/packages/?name=linuxconsole) package.

> **Note:** Do not modify `@$devnode` in the following rule, it is a udev string substitution.

> **Note:** `ATTRS{product}` 's value must match the `iProduct` field and `ATTRS{manufacturer}` 's value must match the `iManufacturer` field in `lsusb -v` output for the Pulse-Eight Adapter's device otherwise the rule below will never trigger. For some adapters the `iProduct` field is not `CEC Adapter` but `USB-CEC Adapter`.

`/etc/udev/rules.d/pulse8-cec-autoattach.rules`
```
SUBSYSTEM=="tty" ACTION=="add" ATTRS{manufacturer}=="Pulse-Eight" ATTRS{product}=="CEC Adapter" TAG+="systemd" ENV{SYSTEMD_WANTS}="pulse8-cec-attach@$devnode.service"
```

`/etc/systemd/system/pulse8-cec-attach@.service`
```
[Unit]
# Should be called as "pulse8-cec-attach@-dev-ttyACM0.service" or similar
Description=Configure USB Pulse-Eight serial device at %I
ConditionPathExists=%I

[Service]
Type=forking
# inputattach is built without systemd daemon support by default, so systemd will have to guess the PID.
# https://sourceforge.net/p/linuxconsole/code/ci/a3366c0d5f82485e6aae7b005ec7a2d9a93bf458/tree/utils/inputattach.c#l1233

ExecStart=/usr/bin/inputattach --daemon --pulse8-cec %I
```

However, USB device connections [are usually reset when the system wakes up from sleep](https://docs.kernel.org/driver-api/usb/persist.html) ([a step known as reset-resume](https://docs.kernel.org/driver-api/usb/power-management.html)) , meaning the serial connection will be lost if the computer is ever suspended, on top of serial connections usually hanging up on resume anyway. This means the above rule has to be triggered again somehow.

Unfortunately, the `cdc_acm` driver in charge of the `ttyACM*` object that the above rule reacts to does not raise any uevent about the connection being reset and the line discipline being lost, and the rule cannot be hooked on the USB device directly. Instead, the most reliable way to get the used rule above to trigger again at the right time is to delete and recreate the `ttyACM*` object by [forcing the USB device to be reconfigured](Udev.md#force-usb-device-features-to-be-re-added-after-suspend) when it resets.

`/etc/udev/rules.d/pulse8-cec-autoattach.rules`
```
# Make sure that power/persist is and stays off,
# in case CONFIG_USB_DEFAULT_PERSIST enables it by default
SUBSYSTEM=="usb" ATTR{manufacturer}=="Pulse-Eight" ATTR{product}=="CEC Adapter" ATTR{power/persist}="0"

SUBSYSTEM=="tty" ACTION=="add" ATTRS{manufacturer}=="Pulse-Eight" ATTRS{product}=="CEC Adapter" TAG+="systemd" ENV{SYSTEMD_WANTS}="pulse8-cec-attach@$devnode.service"

# Force device to be reconfigured when reset after suspend, otherwise the ttyACM link is lost but udev will not notice.
# A usb_dev_uevent with DEVNUM=000 is a sign that the device is being reset before enumeration.
# Re-configuring causes ttyACM to be removed and re-added instead.
SUBSYSTEM=="usb" ACTION=="change" ATTR{manufacturer}=="Pulse-Eight" ATTR{product}=="CEC Adapter" ENV{DEVNUM}=="000" ATTR{bConfigurationValue}=="1" ATTR{bConfigurationValue}="1"
```

This essentially acts as if the USB adapter had been unplugged and re-plugged immediately upon coming out of sleep, ensuring the `SUBSYSTEM=="tty" ACTION=="add"` rule from before gets to run again. This ensures that the systemd service will be restarted as soon as the device is back to a usable state.

## Software setup

Now that the CEC subsystem has something to bind on and that `/dev/cec0` has been created, it is now possible to configure the PC so other CEC devices know about it. When using the command-line, CEC devices are normally controlled via `cec-ctl`, which is part of [v4l-utils](https://archlinux.org/packages/?name=v4l-utils).

### Informing a USB adapter of its physical address

One thing to be aware of is that the CEC pin alone does not have enough information on its own to send a valid CEC message. A CEC adapter that only monitors pin 13 (CEC) cannot know its "physical address", which is a 16 bit value representing its position in the "tree" of HDMI devices in terms of port number.

> **Note:** The TV is the HDMI root and always has address `0.0.0.0`. A device plugged directly into the TV's port HDMI2 will have address `2.0.0.0`. A device plugged into port 6 of an AV receiver, which is itself plugged into the TV's HDMI3 port will be `3.6.0.0`.

The adapter needs to be aware of this physical address in order to complete the *logical address* allocation procedure, which is detailed in the next section. The physical address is communicated over pin 16 (DDC/EDID), so configuring the CEC subsystem includes specifying which display output port is supposed to be associated with that CEC object, in order for the physical address to be extracted from the display's EDID.

One way to find the name of the active connectors is to use `xrandr --query` (which also works on Wayland):

`$ xrandr --query`
```
Screen 0: minimum 16 x 16, current 3840 x 2160, maximum 32767 x 32767
DP-1 connected primary 3840x2160+0+0 (normal left inverted right x axis y axis) 600mm x 340mm
   3840x2160     59.98*+
   2048x1536     59.95  
   ...
HDMI-A-1 connected 3840x2160+0+0 (normal left inverted right x axis y axis) 1440mm x 810mm
   3840x2160     59.98*+
   2048x1536     59.95  
   ...
```

Once the correct port has been identified (for example `HDMI-A-1`), then the sysfs port name can be found by using `ls -1d /sys/class/drm/card*-HDMI-A-1` (such as `card1-HDMI-A-1`). In this case, the corresponding display's EDID data would be kept at `/sys/class/drm/card1-HDMI-A-1/edid`.

The physical address can be previewed like this:

`$ edid-decode --physical-address /sys/class/drm/card1-DP-3/edid`
```
4.0.0.0
```

Given how CEC configuration must be performed every time the `cec` device node is re-created, this is best handled with another udev rule that fires when the `cec` object appears.

> **Note:** Be sure to replace `card1-HDMI-A-1` in the following rule by your connector name.

`/etc/udev/rules.d/cec-configure-autostart.rules`
```
SUBSYSTEM=="cec" KERNEL=="cec0" ACTION=="add" TAG+="systemd" ENV{SYSTEMD_WANTS}="cec0-configure@card1-HDMI-A-1.service"
```

`/etc/systemd/system/cec0-configure@.service`
```
[Unit]
# Should be called as "cec0-configure@card1-HDMI-A-1.service" or similar
Description=Configure CEC adapter cec0 assuming it runs on output %i
AssertPathExists=/sys/class/drm/%i/edid
BindsTo=dev-cec0.device

[Service]  
Type=exec  
# --phys-addr-from-edid-poll checks EDID every tenth of a second
# https://git.linuxtv.org/v4l-utils.git/tree/utils/cec-ctl/cec-ctl.cpp?id=0a195181d771090f3c99d4a6ddb8151352509061#n1977
# Use `Type=oneshot` if using `--phys-addr-from-edid` instead
ExecStart=/usr/bin/cec-ctl --device=0 "--osd-name=%H" --playback "--phys-addr-from-edid-poll=/sys/class/drm/%i/edid"
```

See the next section for more details.

### Obtaining a logical address

Because the bandwidth is so limited, instead of a 16 bit physical address, the CEC protocol uses a shorter 4 bit logical address to mark the origin and destination of each message. Without a logical address, a device can only receive and send broadcast messages. This identifies devices as "Tuner #3" or "Playback Device #1", with a finite number of each. These roles are intended to relate to the [CEC features](HDMI-CEC.md#features) mentioned earlier, namely:

- **Tuner (4 max)**: Should support the "Tuner Control" feature.
- **Recorder (2 max)**: Only type that can use "One Touch Record"; TVs are supposed to ignore related messages coming from other addresses
- **Playback device (3 max)**: General purpose video source. Computers and video game consoles are considered "Playback devices"
- **Backup (2 max)**: Can be used if address allocation fails because too many devices of one type are present

The remaining 4 addresses are reserved for the TV itself, the Audio System, a vague "Specific use device" (possibly a second TV) and the default broadcast/unregistered address. HDMI switches are "transparent" and don't have their own addresses.

Unlike the last times, the required call to cec-ctl is short-lived enough to work directly as part of a udev rule. If you have already created a systemd unit for physical address configuration earlier, this rule would be redundant and can be ignored.

`/etc/udev/rules.d/cec-configure-autostart.rules`
```
SUBSYSTEM=="cec" KERNEL=="cec0" ACTION=="add" RUN+="/usr/bin/cec-ctl '--device=$number' '--osd-name=14_CHARS_MAX' --playback"
```

The above udev rule (and previous systemd unit) uses `--playback` to configure a Playback device. It is, however, generally OK to set the device class to Tuner (`--tuner`) or Recorder (`--record`), whether because there are no more unused playback addresses, or simply to have the PC stand out in the list on TVs that visually set apart each device class in their input menus. The rule also uses `--osd-name=14_CHARS_MAX` to configure the advertised source name to be used in TV menus. As the example name implies, it is limited to 14 ASCII characters only.

### Input-handling daemons

- [cecdaemon-git](https://aur.archlinux.org/packages/cecdaemon-git/) (AUR)
- [libcec-daemon-git](https://aur.archlinux.org/packages/libcec-daemon-git/) (AUR)

### Userspace tools

User access to `/dev/cec*` devices can be granted by enrolling users into the `video` [user group](Users_and_groups.md#group-management). The basic tool for controlling CEC devices is `cec-ctl` from [v4l-utils](https://archlinux.org/packages/?name=v4l-utils). A similar one is `cec-client` from [libcec](https://archlinux.org/packages/?name=libcec), for which there are also Python bindings available in [python-cec](https://aur.archlinux.org/packages/python-cec/) (AUR).

## Uses for CEC

### Remote control pass through

With the `cec0` object now configured, the Linux CEC subsystem should also have created a matching object in `/sys/class/rc`, which acts as an input device that [converts UI Command Code signals into the equivalent keypresses](https://github.com/torvalds/linux/blob/master/drivers/media/rc/keymaps/rc-cec.c).

- The "Power" signal, which is not usually on the remote itself but can be sent via menus, is mapped by default to bring up the "Close session" confirmation screen in KDE, and to immediately suspend the system in GNOME, just like the suspend button on a keyboard.
  - For waking up afterwards, see [#Wake-on-CEC](HDMI-CEC.md#wake-on-cec)
- The arrow buttons are mapped to the arrow navigation keys and will work everywhere.
- The "Back" and "Select" navigation buttons are not mapped to the "Escape" and "Enter" keys, but to the "OK" and "EXIT" media buttons, which are only recognized by some media players.
- "Play", "Pause" and "Stop" work the same as media keys and are recognized everywhere, possibly even when the player is not focused depending on DE configuration.
  - "Rewind", "Fast-forward", "Next track" and "Previous track" are usually ignored, but VLC and Totem acknowledge them
- "Dot" in the number buttons cluster is recognized as the numpad "." key
- Various other keys like "Menu", "Setup", "Audio" and "Record" do nothing by default but can be assigned as valid keyboard shortcuts by most applications.
- The 4 coloured function buttons, the number buttons and the channel +/- buttons, among others, are not picked up as keyboard or media keys by applications, though the evdev key events they raise could still be used by applications that specifically check for them.
- Volume control is usually intercepted by the TV instead of passed on to the source, but is handled as normal volume keys in cases where it is passed through.

### Wake-on-CEC

HDMI devices are usually notified by the television when they become the active source, using the Routing Control feature. This can be used to wake up suspended devices, although this runs into a problem when it comes to computers. Since CEC support is achieved through the Linux kernel or a userspace library, and not handled by the motherboard itself, there is nothing listening to CEC traffic while the computer is suspended.

One of the benefits of the Pulse-Eight adapter, compared to DisplayPort-to-HDMI adapters, is that it can remain powered and active even while its host system is in standby. Once it has been informed of its physical and logical address, if it detects that its USB host is gone, it will continue to operate in "autonomous mode" so long as it remains powered. While in this state, it will keep doing the following:

- Reply to system information inquiries (on-screen name, logical address, current power status, etc.)
- Respond to any "Power" remote signals or `<Set Stream Path>` messages with itself as the destination by sending a power switch event to the PC to wake it up

The Pulse-Eight USB adapter can do that because it registers as a USB keyboard alongside its serial interface. DisplayPort-to-HDMI adapters (including USB-C adapters which use the DisplayPort alt mode) do not have this kind of side-channel, and as a result cannot wake the host like this.

> **This article or section needs expansion.** **Reason:** From my tests, the Pulse-Eight adapter may stop responding after the host has been suspended for some amount of time. Cause still unclear, should be clarified. (Discuss in [Talk:HDMI-CEC#Pulse-Eight:\_Unreliable_wake-on-CEC](https://wiki.archlinux.org/title/Talk:HDMI-CEC#Pulse-Eight:_Unreliable_wake-on-CEC))

Devices with native CEC support, like the Raspberry Pi, don't usually have a suspend mode. While the Pi itself can be powered down, it will not listen to the CEC pin while in this state, and [requires external circuitry](https://forum.kodi.tv/showthread.php?tid=174315&pid=2651811#pid2651811) to be powered on in this way.

### CEC traffic monitoring

An interesting thing that can be done with a device that supports CEC is to just tap the CEC line to see what other devices are saying. Since the CEC line is *physically* interconnected between all devices (even those that do not support CEC), all messages sent by any device are visible by all other devices, no matter their position. In order to log these messages with `cec-ctl`, all that is needed is to run the following:

```
# cec-ctl -d0 --monitor-all --ignore=all,poll
```

One specific message that can usually be left out is the polling message. The logical address allocation procedure doesn't define any mean of releasing said addresses, so the expected way of verifying whether an address has become available is to periodically poll it by sending a message with a source and destination address, but no payload, similar to how [ping](Network_configuration.md#ping) works. If the message is not acknowledged, then it is understood that the device at this logical address "no longer needs/uses it", and will be assumed to no longer exist. Most televisions will therefore poll their downstream devices rather frequently to check their status, and using `--ignore=all,poll` (to ignore all poll messages regardless of provenance) or `--ignore=0,poll` (to only ignore poll messages from the TV) can help reduce noise in the logs.

## See also

- [Kernel documentation for the CEC subsystem](https://docs.kernel.org/admin-guide/media/cec.html)
- [CEC (Consumer Electronics Control) over HDMI](https://elinux.org/CEC_%28Consumer_Electronics_Control%29_over_HDMI), in Embedded Linux Wiki (eLinux.org)
- [HDMI CEC: What? Why? How?](https://www.youtube.com/watch?v=Q6S2FabX2WA), by Hans Verkuil, who wrote most of the CEC subsystem
- [CEC-O-Matic](https://www.cec-o-matic.com/), which allows to create raw CEC messages and gives an overview of what makes up a valid CEC frame
