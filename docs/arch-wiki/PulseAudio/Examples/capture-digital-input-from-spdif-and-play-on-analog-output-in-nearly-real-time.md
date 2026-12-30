---
title: "PulseAudio/Examples: Capture digital input from S/PDIF and play on analog output in (nearly) real time"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PulseAudio/Examples#Capture_digital_input_from_S/PDIF_and_play_on_analog_output_in_(nearly)_real_time"
license: "GFDL-1.3-or-later"
categories: ["Sound"]
revision: 858325
updated: "2025-12-21"
part_of: "PulseAudio/Examples.md"
---

# PulseAudio/Examples: Capture digital input from S/PDIF and play on analog output in (nearly) real time

Sometimes you have a digital sound source that outputs S/PDIF signal encoded in PCM or AC3 (for example a smart TV) and you would like to use your Linux box as a converter for this signal to analog audible signal that you can play on your speakers. The challenge is to have no audible delay between your digital source and analog output (which can result in audio/video out of sync in our smart TV example).

You can use [audio_async_loopback-git](https://aur.archlinux.org/packages/audio_async_loopback-git/) (AUR) tool for that purpose.

The usage is fairly simple. Just connect S/PDIF cable to your sound card digital **input** and issue:

```
$ audio_async_loopback digital-input-device-name latency-in-microseconds
```

For example:

```
$ audio_async_loopback alsa_input.pci-0000_04_00.0.iec958-stereo 12500
```

To find out your *digital-input-device-name*, use command:

```
$ pacmd list-sources | grep 'name:'
```

Usually the digital input contains `iec958` substring. If still unsure, remove grep part from command and check field:

```
properties:
   device.description
```

*latency-in-microseconds* is a matter of trial and error to determine, depending highly of your hardware speed. You can try to omit this parameter, letting audio_async_loopback to determine the latency automatically. If you hear clicks and cracks, increase the value. If sound is clear but audio is out of sync or delayed, decrease the value. You can also do a fine-tuning of different buffers in `config.h` before building the package but this should not be necessary.

Author also recommends setting input volume to 100% (you can do it in your favorite PulseAudio mixer) and setting PulseAudio to work with 48kHz sampling rate for this tool to function correctly.

To set the sampling rate, edit `/etc/pulse/daemon.conf` and change line:

```
default-sample-rate = 44100
```

to:

```
default-sample-rate = 48000
```

To apply changes, [restart](../../Help/Reading.md#control-of-systemd-units) `pulseaudio.service`.
