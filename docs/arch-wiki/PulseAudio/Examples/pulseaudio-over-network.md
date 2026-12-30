---
title: "PulseAudio/Examples: PulseAudio over network"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PulseAudio/Examples#PulseAudio_over_network"
license: "GFDL-1.3-or-later"
categories: ["Sound"]
revision: 858325
updated: "2025-12-21"
part_of: "PulseAudio/Examples.md"
---

# PulseAudio/Examples: PulseAudio over network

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

> **Tip:** The default port is 4713/TCP. It is possible to change the port using the `port=` value, e.g `load-module module-native-protocol-tcp port=port`.

It is also possible to authenticate based on client IP address:

```
load-module module-native-protocol-tcp auth-ip-acl=127.0.0.1;192.168.0.0/24
```

Change the LAN IP subnet to match that of those clients you wish to have access to the server.

## Selecting the server

For a single shell or command you can set the `PULSE_SERVER` [environment variable](../../Environment_variables.md) to the host name or IP address of the desired PulseAudio server:

```
$ env PULSE_SERVER=server-hostname-or-ip ffplay /usr/share/sounds/freedesktop/stereo/audio-channel-front-center.oga
```

Alternatively, you can create or modify `~/.config/pulse/client.conf` or `/etc/pulse/client.conf` to set a default-server persistently:

```
default-server = server-hostname-or-ip
```

It is also possible to specify multiple servers separated by spaces which are subsequently tried by PulseAudio[\[2\]](https://www.freedesktop.org/wiki/Software/PulseAudio/Documentation/User/ServerStrings/):

```
default-server = server1 backup
```

## Selecting the server with Zeroconf

For the remote PulseAudio server to appear in the PulseAudio Device Chooser (`pasystray`), load the appropriate zeroconf modules, and enable the [Avahi](../../Avahi.md) [daemon](../../Systemd.md). On both machines, the client and server, [install](../../Help/Reading.md#installation-of-packages) the [pulseaudio-zeroconf](https://archlinux.org/packages/?name=pulseaudio-zeroconf) package. [Start/enable](../../Help/Reading.md#control-of-systemd-units) `avahi-daemon.service` afterwards.

On the server, add `load-module module-zeroconf-publish` to `/etc/pulse/default.pa`. On the client, add `load-module module-zeroconf-discover` to `/etc/pulse/default.pa`. Now redirect any stream or complete audio output to the remote PulseAudio server by selecting the appropriate sink.

If you have issues with the remote syncs appearing on the client, try restarting the Avahi daemon on the server to rebroadcast the available interfaces.

Run the graphical PulseAudio Volume Control `pavucontrol`. Under the *Output Devices* tab, you should see the local and remote output devices. Under the *Playback* tab, to the left of the "X" Mute Audio button, you should see a box containing the name of an output device. That box is *actually a button*, which will display a drop-down radio-button list of the available output devices, with one output device selected. Selecting an output device from the list will allow the audio stream to be switched to the PulseAudio server associated with that output device. This control is not at all obvious until you have used it, and is especially useful with a remote Headless sound server.

Similarly, under the *Input Devices* tab, local and remote input devices will be seen. And under the *Recording* tab, there will be a box, to the left of the "X" Mute Audio button, with the name of an input device which is actually a button which will display a drop-down radio-button list of available input devices.

## Using RTP/UDP instead of native-protocol-tcp

There are serious issues with trying to send data in real time over TCP, especially over lossy connections like Wi-Fi. This is why [RTP over UDP](https://en.wikipedia.org/wiki/Real-time_Transport_Protocol) was invented. It can be used to increase reliability and reduce latency.

When RTP is working properly, late or dropped packets will just create a few milliseconds of silence instead of a long pause while TCP is orchestrating the packet resend logistics. As an added bonus, if the remote server is ever restarted, the connection will be re-established automatically. However there will no longer be a way to remotely control the server's master volume, with each client machine having its own independent master volume instead.

To use RTP instead of `native-protocol-tcp`, PulseAudio clients must connect to a local PulseAudio server first. This local server then connects to the remote PulseAudio server through RTP.

To use RTP in PulseAudio, install [pulseaudio-rtp](https://archlinux.org/packages/?name=pulseaudio-rtp) on the remote and local servers.

To configure the remote PulseAudio server, add the following to `/etc/pulse/default.pa` (or to `/etc/pulse/system.pa` if running PulseAudio in `--system` mode):

```
load-module module-rtp-recv latency_msec=10 sap_address=0.0.0.0
```

`sap_address=0.0.0.0` is important to prevent PulseAudio from trying to use multicast, which [does not work at all over Wi-Fi](https://datatracker.ietf.org/doc/html/draft-mcbride-mboned-wifi-mcast-problem-statement-01.html#section-1). Use `latency_msec` to tune the receiving buffer size on the remote end. If you find the audio is spotty, try increasing this number. If you care more about latency, try decreasing it. Restart the remote server to cause the changes to take effect.

To configure the local PulseAudio server, add the following to `/etc/pulse/default.pa`:

```
load-module module-null-sink sink_name=rtp sink_properties="device.description='RTP'"
load-module module-rtp-send source=rtp.monitor destination_ip=remote_host
```

`remote_host` is the host name of the remote PulseAudio server.

After restarting the local server, a new sink labelled "RTP" will appear in *pavucontrol*. To route a particular client's output to it, find the client under the *Playback* tab, then change the client from its current sink (e.g. "Built-in Audio Analog Stereo") to "RTP". To use the RTP sink by default for all clients, add this to `/etc/pulse/default.pa`, then restart the local PulseAudio server:

```
set-default-sink rtp
```

## Enable autodiscover AirPlay (raop) server support

To autodiscover and use a AirPlay server, ensure the [pulseaudio-zeroconf](https://archlinux.org/packages/?name=pulseaudio-zeroconf) is installed and [Avahi](../../Avahi.md) is running (this is for autodetection itself). Also install [pulseaudio-rtp](https://archlinux.org/packages/?name=pulseaudio-rtp) (for the raop protocol). Then, add the following to `/etc/pulse/default.pa`:

```
load-module module-raop-discover
```

Restart `pulseaudio.service` and devices should automatically appear in the list of sinks.

This example is taken from [julianxhokaxhiu's gist](https://gist.github.com/julianxhokaxhiu/e0891db7193f2df6ee57f20cbaaa2a8b).
