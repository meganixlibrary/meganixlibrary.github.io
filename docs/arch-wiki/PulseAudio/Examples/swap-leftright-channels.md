---
title: "PulseAudio/Examples: Swap left/right channels"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PulseAudio/Examples#Swap_left/right_channels"
license: "GFDL-1.3-or-later"
categories: ["Sound"]
revision: 858325
updated: "2025-12-21"
part_of: "PulseAudio/Examples.md"
---

# PulseAudio/Examples: Swap left/right channels

This is the same as "reverse stereo", where the left and right channels are to be swapped.

First, identify the card you want its channels swapped:

```
$ cat /proc/asound/cards
```

and use the name string for the device you wish to use (the one in square brackets, e.g. `[Intel]`).

Add the following line somewhere before `load-module module-udev-detect`:

`/etc/pulse/default.pa`
```
load-module module-alsa-sink device=hw:device_name channel_map=right,left
```

Then restart PulseAudio.

[PulseAudio FAQ: How can I reverse my left and right speaker channels?](https://www.freedesktop.org/wiki/Software/PulseAudio/FAQ/#howcanireversemyleftandrightspeakerchannels)

Alternatively, you can create a virtual device using `module-remap-sink` [\[3\]](https://superuser.com/a/144252):

```
load-module module-remap-sink sink_name=reverse-stereo master=0 channels=2 master_channel_map=front-right,front-left channel_map=front-left,front-right
set-default-sink reverse-stereo
```
