---
title: "PulseAudio/Examples: Invert phase of one audio channel"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PulseAudio/Examples#Invert_phase_of_one_audio_channel"
license: "GFDL-1.3-or-later"
categories: ["Sound"]
revision: 858325
updated: "2025-12-21"
part_of: "PulseAudio/Examples.md"
---

# PulseAudio/Examples: Invert phase of one audio channel

This is useful for compensating when one of your speakers is wired with the wrong polarity. To test if this is needed, see [\[4\]](https://www.audiocheck.net/audiotests_polaritycheck.php).

Adapted from a more general example of [Assigning a LADSPA filter to a single audio channel](https://askubuntu.com/a/194345). Requires [swh-plugins](https://archlinux.org/packages/?name=swh-plugins).

```
#!/bin/sh
master="alsa_output.pci-0000_07_00.0.analog-stereo"
pacmd load-module module-ladspa-sink sink_name=ladspa_out sink_master="$master" plugin=inv_1429 label=inv
pacmd load-module module-remap-sink sink_name=remapR master=ladspa_out channels=1 master_channel_map=front-right channel_map=front-right
pacmd load-module module-remap-sink sink_name=remapL master="$master" channels=1 master_channel_map=front-left channel_map=front-left
pacmd load-module module-combine-sink sink_name=invert sink_properties=device.description='"Invert\ phase"' slaves=remapL,remapR channels=2
```
