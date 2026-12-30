---
title: "PulseAudio/Examples: Set default input source"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PulseAudio/Examples#Set_default_input_source"
license: "GFDL-1.3-or-later"
categories: ["Sound"]
revision: 858325
updated: "2025-12-21"
part_of: "PulseAudio/Examples.md"
---

# PulseAudio/Examples: Set default input source

List available input sources:

`$ pacmd list-sources | grep -e 'index:' -e device.string -e 'name:'`
```
  index: 0
    name: <input>
      device.string = "hw:2"
* index: 1
    name: <oss_input.dsp>
      device.string = "/dev/dsp"
  index: 2
    name: <alsa_output.pci-0000_04_01.0.analog-stereo.monitor>
```

The `*` in front of the index indicates the current default input.

To set a system wide default, add the source name in the `default.pa` file:

`/etc/pulse/default.pa`
```
...
set-default-source alsa_output.pci-0000_04_01.0.analog-stereo.monitor
...
```

For temporary use:

```
$ pacmd set-default-source alsa_output.pci-0000_04_01.0.analog-stereo.monitor
```

> **Tip:** The default source can be referred as `@DEFAULT_SOURCE@` in commands, for example: `$ pactl set-source-mute @DEFAULT_SOURCE@ toggle`.
