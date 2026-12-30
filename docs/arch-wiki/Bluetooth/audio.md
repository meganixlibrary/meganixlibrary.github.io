---
title: "Bluetooth: Audio"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Bluetooth#Audio"
license: "GFDL-1.3-or-later"
categories: ["Bluetooth"]
revision: 887931
updated: "2026-10-15"
part_of: "Bluetooth.md"
---

# Bluetooth: Audio

You will typically need to take an additional step to integrate the audio server with Bluetooth. This is detailed in the below sections.

See the [Bluetooth headset](../Bluetooth_headset.md) page for more information about Bluetooth audio and Bluetooth headsets.

## PulseAudio

In order to be able to use audio equipment like Bluetooth headphones or speakers, you need to install the additional [pulseaudio-bluetooth](https://archlinux.org/packages/?name=pulseaudio-bluetooth) package. Make sure to restart [PulseAudio](../PulseAudio.md) to make the installation take effect: `pulseaudio -k`. With a default PulseAudio installation (specifically, using a user instance with the packaged `default.pa`) you should immediately be able to stream audio from a Bluetooth device to your speakers. [\[3\]](https://gitlab.freedesktop.org/pulseaudio/pulseaudio/-/blob/stable-16.x/src/daemon/default.pa.in#L84-93)

If you have a system-wide PulseAudio setup make sure the user running the daemon (usually `pulse`) is in the `lp` group and you load the Bluetooth modules in your PulseAudio config:

`/etc/pulse/system.pa`
```
...
load-module module-bluetooth-policy
load-module module-bluetooth-discover
...
```

Optionally, add `load-module module-switch-on-connect` if you want to auto-switch all audio to the Bluetooth device.

## PipeWire

[PipeWire](../PipeWire.md) as of v0.3.19 enables its Bluetooth support by default.

## ALSA

> **Note:** Bluez5 has dropped direct integration for [ALSA](../Advanced_Linux_Sound_Architecture.md) and supports [PulseAudio](../PulseAudio.md) only. Follow the instructions below if you cannot or do not want to use PulseAudio.

First, ensure that your Bluetooth audio device is correctly paired and connected to the system.

Then, install [bluez-alsa-git](https://aur.archlinux.org/packages/bluez-alsa-git/) (AUR), start (and enable) the `bluealsa` service, and add your user to the `audio` group.

Run the following command to check if everything is working as intended (replace `XX:XX:XX:XX:XX:XX` and `FILE.wav` below):

```
$ aplay -D bluealsa:SRV=org.bluealsa,DEV=XX:XX:XX:XX:XX:XX,PROFILE=a2dp FILE.wav
```

Finally, add the following lines to your `~/.asoundrc`:

`~/.asoundrc`
```
defaults.bluealsa {
    service "org.bluealsa"
    device "XX:XX:XX:XX:XX:XX"
    profile "a2dp"
}
```

You can now use the `bluealsa` device to reach your Bluetooth audio device. Volume management is conducted normally via `alsamixer` with the option `-D bluealsa`.
