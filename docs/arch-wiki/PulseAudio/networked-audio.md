---
title: "PulseAudio: Networked audio"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PulseAudio#Networked_audio"
license: "GFDL-1.3-or-later"
categories: ["Sound"]
revision: 861028
updated: "2026-01-13"
part_of: "PulseAudio.md"
---

# PulseAudio: Networked audio

> **This article or section is a candidate for merging with [PulseAudio/Examples#PulseAudio over network](Examples/pulseaudio-over-network.md).** **Notes:** No need for two separate sections. (Discuss in [Talk:PulseAudio](https://wiki.archlinux.org/title/Talk:PulseAudio))

One of PulseAudio's unique features is its ability to stream audio from clients over TCP to a server running the PulseAudio daemon reliably within a LAN. Ensure that client and server systems agree on the time (i.e., use NTP), or audio streams may be choppy or may not work at all. For a more detailed guide visit the [official PulseAudio documentation](https://www.freedesktop.org/wiki/Software/PulseAudio/Documentation/User/Network/).

To enable the TCP module on the server (the computer that actually outputs sound), create the following *.pa* file:

`/etc/pulse/default.pa.d/tcp.pa`
```
load-module module-native-protocol-tcp
```

Or you can use the [paprefs](https://archlinux.org/packages/?name=paprefs) GUI application (root is not required). Go to *Network Server > Enable network access to local sound devices*.

To make sure `module-native-protocol-tcp` is loaded on the server, you can use:

```
$ pacmd list-modules | grep module-native-protocol-tcp
```

It is a requirement that both the client and server share the same cookie. Ensure that the clients and server share the same cookie file found under `~/.config/pulse/cookie`. It does not matter whose cookie file you use (the server or a client's), just that the server and client(s) share the same one.

If it is undesirable to copy the cookie file from clients, anonymous clients can access the server by passing `auth-anonymous` to `module-native-protocol-tcp` on the server (again in `/etc/pulse/default.pa.d/`):

```
load-module module-native-protocol-tcp auth-anonymous=1
```

It is also possible to authenticate based on client IP address:

```
load-module module-native-protocol-tcp auth-ip-acl=127.0.0.1;192.168.0.0/24
```

Change the LAN IP subnet to match that of those clients you wish to have access to the server.

## Starting system-wide on boot

The PulseAudio daemon normally starts as a user service when a user logs in and attempts to play some sort of audio. For running a dedicated PulseAudio server accepting client connections over TCP, the daemon must be started on boot as a system service. Note [that in most desktop use cases, system mode likely is not the right choice](https://www.freedesktop.org/wiki/Software/PulseAudio/Documentation/User/WhatIsWrongWithSystemWide/).

To run PulseAudio in a system mode, first we need to set up users and groups needed by system-wide PulseAudio server instance [\[14\]](https://www.freedesktop.org/wiki/Software/PulseAudio/Documentation/User/SystemWide/):

1. Add user `pulse`. PulseAudio daemon switches to this user after starting.
   ```
   # useradd -d /var/run/pulse -s /usr/bin/nologin -G audio pulse
   ```
2. Optionally add user `pulse` to the `bluetooth` group, if you have it (BlueZ) and want PulseAudio to use Bluetooth.
   ```
   # usermod -aG bluetooth pulse
   ```
3. Add group `pulse-access`. This group is used by PulseAudio server for access control.
   ```
   # groupadd pulse-access
   ```
4. Add users to `pulse-access` group, if you want them to have access to the system-wide PulseAudio instance.
   ```
   # usermod -aG pulse-access root
   ```

Create the service `pulseaudio.service` in `/etc/systemd/system` containing the following:

`/etc/systemd/system/pulseaudio.service`
```
[Unit]
Description=Sound Service

[Service]
# Note that notify will only work if --daemonize=no
Type=notify
ExecStart=/usr/bin/pulseaudio --daemonize=no --exit-idle-time=-1 --disallow-exit=true --system --disallow-module-loading
Restart=always

[Install]
WantedBy=default.target
```

> **Tip:** When PulseAudio starts in the system mode, it will change its user and group from `root` to `pulse`.[\[15\]](https://www.freedesktop.org/wiki/Software/PulseAudio/Documentation/User/SystemWide/) The user and group name is [hard-coded](https://github.com/pulseaudio/pulseaudio/blob/7f4d7fcf5f6407913e50604c6195d0d5356195b1/meson_options.txt#L12): starting the service as pulse user does not work and PulseAudio complains that it is not root.

Then [enable](../Help/Reading.md#control-of-systemd-units) `pulseaudio.service` at the system level. You will also need to disable the user-level PulseAudio service across the whole system by [masking](../Help/Reading.md#control-of-systemd-units) the `pulseaudio.socket` with the `--global` flag.

This is necessary even if you are accessing the system over SSH, to make sure the user-level PulseAudio service will never start.

When PulseAudio starts in the system mode, `/etc/pulse/system.pa` is used instead of `default.pa`, so be sure to put any necessary settings in `system.pa`.

## Selecting the server

For a single shell or command you can set the `PULSE_SERVER` [environment variable](../Environment_variables.md) to the host name or IP address of the desired PulseAudio server:

```
$ env PULSE_SERVER=server-hostname-or-ip mplayer test.mp3
```

Alternatively, you can create or modify `~/.config/pulse/client.conf` or `/etc/pulse/client.conf` to set a default-server persistently:

```
default-server = server-hostname-or-ip
```

It is also possible to specify multiple servers separated by spaces which are subsequently tried by PulseAudio[\[16\]](https://www.freedesktop.org/wiki/Software/PulseAudio/Documentation/User/ServerStrings/):

```
default-server = server1 backup
```
