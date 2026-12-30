---
title: "PulseAudio/Examples: ALSA monitor source"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PulseAudio/Examples#ALSA_monitor_source"
license: "GFDL-1.3-or-later"
categories: ["Sound"]
revision: 858325
updated: "2025-12-21"
part_of: "PulseAudio/Examples.md"
---

# PulseAudio/Examples: ALSA monitor source

To be able to record from a monitor source (a.k.a. "What-U-Hear", "Stereo Mix") using an ALSA application, run `pactl list` to find out the name of the source in PulseAudio (e.g. `alsa_output.pci-0000_00_1b.0.analog-stereo.monitor`). Then install [pulseaudio-alsa](https://archlinux.org/packages/?name=pulseaudio-alsa) and add lines like the following to `/etc/asound.conf` or `~/.asoundrc` (see [PulseAudio#ALSA](../back-end-configuration.md#alsa) for details):

```
pcm.pulse_monitor {
  type pulse
  device alsa_output.pci-0000_00_1b.0.analog-stereo.monitor
}

ctl.pulse_monitor {
  type pulse
  device alsa_output.pci-0000_00_1b.0.analog-stereo.monitor
}
```

Now you can select `pulse_monitor` as a recording source.

Alternatively, you can use *pavucontrol* to do this: make sure you have set up the display to *All Input Devices*, then select *Monitor of \[your sound card\]* as the fallback recording source.
