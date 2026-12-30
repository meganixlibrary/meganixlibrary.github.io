---
title: "PulseAudio/Examples: Monitor specific output"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PulseAudio/Examples#Monitor_specific_output"
license: "GFDL-1.3-or-later"
categories: ["Sound"]
revision: 858325
updated: "2025-12-21"
part_of: "PulseAudio/Examples.md"
---

# PulseAudio/Examples: Monitor specific output

It is possible to monitor a specific output, for example to stream audio from a music player into a VoIP application. Simply create a null output device:

```
$ pactl load-module module-null-sink sink_name=name sink_properties=device.description=description
```

In PulseAudio Volume Control (*pavucontrol*), under the *Playback* tab, change the output of an application to "*name*", and in the *Recording* tab change the input of an application to "Monitor of *name*". Audio will now be outputted from one application into the other.
