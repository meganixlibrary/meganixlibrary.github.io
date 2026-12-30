---
title: "Shairport Sync"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Shairport_Sync"
license: "GFDL-1.3-or-later"
aliases: ["Shairport"]
categories: ["Audio", "Streaming"]
revision: 881247
updated: "2026-07-12"
---

# Shairport Sync

[Shairport Sync](https://github.com/mikebrady/shairport-sync) is an [AirPlay](https://en.wikipedia.org/wiki/AirPlay) audio player — it plays audio streamed from iTunes, iOS devices and third-party AirPlay sources such as ForkedDaapd and others. Audio played by a Shairport Sync-powered device stays synchronised with the source and hence with similar devices playing the same source. In this way, synchronised multi-room audio is possible without difficulty.

Shairport Sync does not support AirPlay video or photo streaming.

Shairport Sync is a fork of the original Shairport which was based on reverse-engineering Apple's key used in its AirPort Express. Be advised that this functionality may be removed at Apple's discretion.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [shairport-sync](https://archlinux.org/packages/?name=shairport-sync) package.

> **Note:** Shairport Sync requires the [Avahi](Avahi.md) and [nqptp](https://archlinux.org/packages/?name=nqptp) daemon to be running. You can [start/enable](Help/Reading.md#control-of-systemd-units) `avahi-daemon.service` and `nqptp.service` using systemd.

## Configuration

The configuration file can be found at `/etc/shairport-sync.conf`. It contains useful comments and configuration hints. More documentation is available in the [README](https://github.com/mikebrady/shairport-sync/blob/master/README.md#configuring-shairport-sync) file.

### Audio backend

Shairport Sync works well with [PulseAudio](PulseAudio.md), while the timing information is not as accurate as that of [ALSA](Advanced_Linux_Sound_Architecture.md) or sndio, it is often impractical to remove or disable PulseAudio. In that case, the *pa* backend can be used.[\[1\]](https://github.com/mikebrady/shairport-sync/blob/master/README.md#more-information)

If you would like to change the backend, check the list of output devices, e.g. by using tools from [alsa-utils](https://archlinux.org/packages/?name=alsa-utils), and look at the raw audio device, like:

`$ aplay -L`
```
...
sysdefault:CARD=PCH
    HDA Intel PCH, ALC269VC Analog
    Default Audio Device
...
```

Then add the device name:

`/etc/shairport-sync.conf`
```
// These are parameters for the "alsa" audio back end.
// For this section to be operative, Shairport Sync must be built with the following configuration flag:
// --with-alsa
alsa =
{
    output_device = "sysdefault";
}
```

## System service

### Starting

[Start](Help/Reading.md#control-of-systemd-units)/[enable](Help/Reading.md#control-of-systemd-units) `shairport-sync.service`.

### Daemon Setup

If you want to run shairport-sync as a daemon you will need to have a folder created in `/run` which is a tempfs by default in Arch Linux. To have a folder created automatically on boot create a tempfiles configuration file, for example:

`/usr/lib/tmpfiles.d/shairport-sync.conf`
```
d /run/shairport-sync 0755 username group
```

you can now use `shairport-sync -d` to run shairport-sync as a daemon, and `shairport-sync -k` to kill the daemon.

## User service

According to the [author](https://github.com/mikebrady/shairport-sync/issues/471#issuecomment-394089069), the PulseAudio backend with the default PulseAudio configuration can only work as a [user service](Systemd/User.md). As of 2022-01-27, it seems to just work as a system service with pulseaudio (pipewire-pulse) without modification, not needing the user service.

To run *shairport-sync* as user daemon, you can add it to the desktop environment autostart, or [enable](Help/Reading.md#control-of-systemd-units) `shairport-sync.service` as a [user unit](Systemd/User.md).

Next, [edit](Systemd.md#editing-provided-units) `shairport-sync.service` and comment out the next lines:

```
[Unit]
...
#Requires=avahi-daemon.service
#After=avahi-daemon.service
...
[Service]
...
#User=shairport-sync
#Group=shairport-sync
...
```

Now, you are ready to [enable/start](Help/Reading.md#control-of-systemd-units) `shairport-sync.service` [as user](Systemd/User.md):

To obtain logs, use the [journal](Systemd/Journal.md) or check the [unit status](Help/Reading.md#control-of-systemd-units).
