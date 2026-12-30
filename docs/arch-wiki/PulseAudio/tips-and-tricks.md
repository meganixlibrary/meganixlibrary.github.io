---
title: "PulseAudio: Tips and tricks"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PulseAudio#Tips_and_tricks"
license: "GFDL-1.3-or-later"
categories: ["Sound"]
revision: 861028
updated: "2026-01-13"
part_of: "PulseAudio.md"
---

# PulseAudio: Tips and tricks

> **This article or section is a candidate for merging with [PulseAudio/Examples](Examples.md).** **Notes:** Same topic. (Discuss in [Talk:PulseAudio](https://wiki.archlinux.org/title/Talk:PulseAudio))

## Keyboard volume control

[Map](../Keyboard_input.md) the following commands to your volume keys: `XF86AudioRaiseVolume`, `XF86AudioLowerVolume` and `XF86AudioMute`.

First find out which sink corresponds to the audio output you would like to control. To list available sinks:

```
$ pactl list sinks short
```

Suppose sink 0 is to be used, to raise the volume:

```
$ sh -c "pactl set-sink-mute 0 false ; pactl set-sink-volume 0 +5%"
```

To lower the volume:

```
$ sh -c "pactl set-sink-mute 0 false ; pactl set-sink-volume 0 -5%"
```

To mute/unmute the volume:

```
$ pactl set-sink-mute 0 toggle
```

To mute/unmute the microphone:

```
$ pactl set-source-mute 1 toggle
```

> **Tip:**
> - To have keyboard shortcuts operate always on the default sink, specify `@DEFAULT_SINK@` as the sink number, for example `pactl set-sink-mute @DEFAULT_SINK@ toggle`.
> - For more advanced control, such as limiting the maximum volume, consider using one of the [console front-ends](installation.md#console).

## Play sound from a non-interactive shell (systemd service, cron)

Replace `user` with the user running PulseAudio:

```
# machinectl shell --uid=user .host /usr/bin/paplay /usr/share/sounds/freedesktop/stereo/complete.oga
```

## X11 Bell Events

To get PulseAudio to handle X11 bell events, run the following commands after the X11 session has been started:

```
$ pactl upload-sample /usr/share/sounds/freedesktop/stereo/bell.oga bell-window-system
$ pactl load-module module-x11-bell display=$DISPLAY
```

Or use configuration files `/etc/pulse/default.pa.d/` or `~/.config/pulse/default.pa`:

`~/.config/pulse/default.pa`
```
.include /etc/pulse/default.pa

# audible bell
load-sample-lazy bell-window-system /usr/share/sounds/freedesktop/stereo/bell.oga
load-module module-x11-bell
```

To adjust the volume of the X11 bell, run the following command:

```
$ xset b 100
```

100 is a percentage. This requires the [xorg-xset](https://archlinux.org/packages/?name=xorg-xset) package. See [Autostarting](../Autostarting.md) for a way to run these commands automatically when the X11 session is started.

## Switch on connect

The [switch-on-connect](https://www.freedesktop.org/wiki/Software/PulseAudio/Documentation/User/Modules/#module-switch-on-connect) module switches the output sound to new devices when connected. For example, if you plug in a USB headset, the output will be switched to that. If you unplug it, the output will be set back to the last device.

This module is disabled by default for being too aggressive, but can be enabled by adding the line `load-module module-switch-on-connect` to your `~/.config/pulse/default.pa`.

> **Note:** This does not work with some devices, see [PulseAudio/Troubleshooting#ALSA channels mute when headphones are plugged/unplugged improperly](Troubleshooting.md#alsa-channels-mute-when-headphones-are-pluggedunplugged-improperly).

## Script for switching output ports

Some sound cards present the option of multiple analog outputs, being switchable through using PulseAudio ports. But switching manually can become a chore, so you can automate this with the *pactl* command.

List available ports:

`$ LC_ALL=C.UTF-8 pactl list sinks`
```
Sink #0
	...
	Ports:
		analog-output-speaker: Speakers (type: Speaker, priority: 10000, availability unknown)
		analog-output-headphones: Headphones (type: Headphones, priority: 9900, not available)
	Active Port: analog-output-speaker
```

Current port can be obtained through:

```
$ LC_ALL=C.UTF-8 pactl list sinks | grep "Active Port" | cut -d ' ' -f 3-
```

Switch the active port:

```
$ pactl set-sink-port sink-index port
```

This process can be automated through a simple script. This script then can be given a shortcut by the user:

`~/pa.sh (or anything the user wants)`
```
#!/bin/sh

# This script uses notify-send from the libnotify package to warn the user of the currently swapped to port.
# User could adapt it to their needs or change it.

CURRENT_PORT=$(LC_ALL=C.UTF-8 pactl list sinks | grep "Active Port" | cut -d ' ' -f 3-)

if [ "$CURRENT_PORT" = "analog-output-speaker" ] ; then
  pactl set-sink-port 0 "analog-output-headphones"
  notify-send --expire-time=2000 "PulseAudio" "Headphones"
else
  pactl set-sink-port 0 "analog-output-speaker"
  notify-send --expire-time=2000 "PulseAudio" "Speakers"
fi
```

This script is intended to swap between two ports. First checking the current port then swapping it. Users might need to change the sink index number and the port names to fit their machine.

## Disable muting media on entering voice call (module-role-cork)

When entering a voice call (e.g. in Microsoft Teams, maybe others too) any media applications might be muted. To disable this behaviour you can simply disable this module in PulseAudio configuration:

`/etc/pulse/default.pa.d/no-cork.pa`
```
unload-module module-role-cork
```
