---
title: "PulseAudio: Applications"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PulseAudio#Applications"
license: "GFDL-1.3-or-later"
categories: ["Sound"]
revision: 861028
updated: "2026-01-13"
part_of: "PulseAudio.md"
---

# PulseAudio: Applications

## QEMU

Refer to [QEMU#Creating an audio backend](../QEMU/audio.md#creating-an-audio-backend) for a detailed guide on how to configure PulseAudio within [QEMU](../QEMU.md).

## AlsaMixer.app

Install [pulseaudio-alsa](https://archlinux.org/packages/?name=pulseaudio-alsa) and make [alsamixer.app](https://aur.archlinux.org/packages/alsamixer.app/) (AUR) dockapp for the [windowmaker](https://archlinux.org/packages/?name=windowmaker) use PulseAudio, e.g.:

```
$ AlsaMixer.app --device pulse
```

Here is a two examples where the first one is for ALSA and the other one is for PulseAudio. You can run multiple instances of it. Use the `-w` option to choose which of the control buttons to bind to the mouse wheel.

```
$ AlsaMixer.app -3 Mic -1 Master -2 PCM --card 0 -w 1
$ AlsaMixer.app --device pulse -1 Capture -2 Master -w 2
```

See [#ALSA](back-end-configuration.md#alsa) for details.

## XMMS2

Make it switch to PulseAudio output:

```
$ xmms2 server config output.plugin pulse
```

and to ALSA:

```
$ xmms2 server config output.plugin alsa
```

To make XMMS2 use a different output sink, e.g.:

```
$ xmms2 server config pulse.sink alsa_output.pci-0000_04_01.0.analog-stereo.monitor
```

See also [the official guide](https://github.com/xmms2/wiki/wiki/Using-the-application).

## KDE Plasma Workspaces and Qt

PulseAudio will automatically be used by KDE / Qt applications. It is supported by default in the KDE sound mixer. For more information see the [KDE page in the PulseAudio wiki](https://www.freedesktop.org/wiki/Software/PulseAudio/Desktops/KDE/).

If the phonon-gstreamer backend is used for [Phonon](../KDE/configuration.md#phonon), GStreamer should also be configured as described in [#GStreamer](back-end-configuration.md#gstreamer).

## Audacious

[Audacious](../Audacious.md) natively supports PulseAudio. In order to use it, set *File > Settings > Audio > Output plugin > PulseAudio Output*.

## Music Player Daemon (MPD)

[Configure](https://mpd.fandom.com/wiki/PulseAudio) [MPD](../Music_Player_Daemon.md) to use PulseAudio. See also [Music Player Daemon/Tips and tricks#PulseAudio](../Music_Player_Daemon/Tips_and_tricks.md#pulseaudio).

## MPlayer

[MPlayer](../MPlayer.md) natively supports PulseAudio output with the `-ao pulse` option. It can also be configured to default to PulseAudio output, in `~/.mplayer/config` for per-user, or `/etc/mplayer/mplayer.conf` for system-wide:

`/etc/mplayer/mplayer.conf`
```
ao=pulse
```

## mpv

[mpv](../Mpv.md) supports PulseAudio same as written for [#MPlayer](applications.md#mplayer). Configuration in `~/.config/mpv/mpv.conf` per-user, or `/etc/mpv/mpv.conf` system-wide.

## guvcview

[guvcview](https://archlinux.org/packages/?name=guvcview) when using the PulseAudio input from a [Webcam](../Webcam_setup.md) may have the audio input suspended resulting in no audio being recorded. You can check this by executing:

```
$ pactl list sources
```

If the audio source is "suspended" then create the folowing *.pa* file:

`/etc/pulse/default.pa.d/no-module-suspend-on-idle.pa`
```
unload-module module-suspend-on-idle
```

And then either restarting PulseAudio or your computer will only idle the input source instead of suspending it. guvcview will then correctly record audio from the device.
