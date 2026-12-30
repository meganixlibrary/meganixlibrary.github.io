---
title: "PulseAudio/Examples: Set the default output sink"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PulseAudio/Examples#Set_the_default_output_sink"
license: "GFDL-1.3-or-later"
categories: ["Sound"]
revision: 858325
updated: "2025-12-21"
part_of: "PulseAudio/Examples.md"
---

# PulseAudio/Examples: Set the default output sink

To list the output sinks available, type the following command:

`$ pacmd list-sinks | grep -e 'name:' -e 'index:'`
```
  * index: 0
	name: <alsa_output.pci-0000_04_01.0.analog-stereo>
    index: 1
	name: <combined>
```

The `*` in front of the index indicates the current default output.

To set a system wide default, add the source name in the `default.pa` file:

`/etc/pulse/default.pa`
```
...
set-default-sink alsa_output.pci-0000_04_01.0.analog-stereo
...
```

or per-user configuration `default.pa` file (which loads the default configuration from `/etc/pulse/default.pa` and overwrites the lines specified in this file):

`~/.config/pulse/default.pa`
```
.include /etc/pulse/default.pa
...
set-default-sink alsa_output.pci-0000_04_01.0.analog-stereo
...
```

When done then you can logout/login or restart PulseAudio manually for these changes to take effect.

> **Note:**
> - The numbering of sinks is not guaranteed to be persistent, so all sinks in the `default.pa` file should be identified by the name.
> - For quick identification at runtime (e.g. to manage sound volume), you can use the sink index instead of the sink name:
>   ```
>   $ pactl set-sink-volume 0 +3%
>   $ pactl set-sink-volume 0 -3%
>   $ pactl set-sink-mute 0 toggle
>   ```
> - To avoid unnecessary overriding of 100% normal volume it is better to use alternative utilities for managing of sound. See the [forum thread](https://bbs.archlinux.org/viewtopic.php?id=124513) for more information.

> **Tip:** The default sink can be referred as `@DEFAULT_SINK@` in commands, for example: `$ pactl set-sink-volume @DEFAULT_SINK@ +5%`.
