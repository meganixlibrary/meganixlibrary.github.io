---
title: "PulseAudio/Examples: Simultaneous HDMI and analog output"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PulseAudio/Examples#Simultaneous_HDMI_and_analog_output"
license: "GFDL-1.3-or-later"
categories: ["Sound"]
revision: 858325
updated: "2025-12-21"
part_of: "PulseAudio/Examples.md"
---

# PulseAudio/Examples: Simultaneous HDMI and analog output

PulseAudio allows for simultaneous output to multiple sources. In this example, some applications are configured to use HDMI while others are configured to use analog. Multiple applications are able to receive audio at the same time. (*aplay* is from the [alsa-utils](https://archlinux.org/packages/?name=alsa-utils) package.)

`$ aplay -l`
```
**** List of PLAYBACK Hardware Devices ****
card 0: Intel [HDA Intel], device 0: ALC889A Analog [ALC889A Analog]
  Subdevices: 0/1
  Subdevice #0: subdevice #0
card 0: Intel [HDA Intel], device 1: ALC889A Digital [ALC889A Digital]
  Subdevices: 1/1
  Subdevice #0: subdevice #0
card 0: Intel [HDA Intel], device 3: HDMI 0 [HDMI 0]
  Subdevices: 0/1
  Subdevice #0: subdevice #0
```

Or by using the *pacmd* command:

`$ pacmd list-sinks | grep -e 'name:' -e 'alsa.card ' -e 'alsa.device '`
```
name: <alsa_output.pci-0000_00_1b.0.analog-stereo>
		alsa.device = "0"
		alsa.card = "0"
```

The key to a configuration like this is to understand that whatever is selected in *pavucontrol* under *Configuration > Internal Audio* is the default device. Load *pavucontrol > Configuration* and select HDMI as the profile.

To setup the analog device as a secondary source, add the following to `/etc/pulse/default.pa` or `~/.config/pulse/default.pa`:

```
### Load analog device
load-module module-alsa-sink device=hw:card,device
load-module module-combine-sink sink_name=combined
set-default-sink combined
```

Restart PulseAudio, run *pavucontrol* and select the *Output Devices* tab. Three settings should be displayed:

1. Internal Audio Digital Stereo (HDMI)
2. Internal Audio
3. Simultaneous output to Internal Audio Digital Stereo (HDMI), Internal Audio

Now start a program that will use PulseAudio such as MPlayer, VLC, mpd, etc. and switch to the *Playback* tab. A drop-down list should be available for the running program to select one of the three sources.

Also see [this thread](https://bbs.archlinux.org/viewtopic.php?id=118026) for a variation on this theme and [PulseAudio FAQ](https://www.freedesktop.org/wiki/Software/PulseAudio/FAQ/#caniusepulseaudiotoplaybackmusicontwosoundcardssimultaneously).

## Alternative solution using module-loopback with delay compensation

If the example above does not work for you, for instance because of echos / delays, you can try the following configuration.

In this case, the HDMI-Audio was 65ms behind analog when using `module-combine-sink`.

Add these lines somewhere before `load-module module-udev-detect` to make sure it will not conflict with this manual configuration.

`/etc/pulse/default.pa`
```
[...]
load-module module-alsa-sink device=hw:0,0 sink_name=analog sink_properties=device.description=analog
load-module module-alsa-sink device=hw:0,1 sink_name=digital sink_properties=device.description=digital
load-module module-alsa-sink device=hw:0,3 sink_name=hdmi sink_properties=device.description=hdmi
load-module module-loopback sink=analog latency_msec=65
[...]
set-default-sink hdmi
```
