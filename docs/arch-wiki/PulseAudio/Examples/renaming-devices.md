---
title: "PulseAudio/Examples: Renaming devices"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PulseAudio/Examples#Renaming_devices"
license: "GFDL-1.3-or-later"
categories: ["Sound"]
revision: 858325
updated: "2025-12-21"
part_of: "PulseAudio/Examples.md"
---

# PulseAudio/Examples: Renaming devices

Sound devices will sometimes have confusing names assigned to them by default. Names like "CM106 Like Sound Device" are not very descriptive. This can be easily fixed and it works for both PulseAudio sources and sinks.

The easiest method is to add the following lines to the end of the `/etc/pulse/default.pa` file.

To update a source name:

```
update-source-proplist device_name device.description="new_name"
```

And to update a sink name:

```
update-sink-proplist device_name device.description="new_name"
```

The device name can be queried using the command `pacmd list-sources | grep name:` for sources, or `pacmd list-sinks | grep name:` for sinks.

This configuration can also be persisted on a per-user basis:

`~/.config/pulse/default.pa`
```
#!/usr/bin/pulseaudio -nF

## Include defaults
.include /etc/pulse/default.pa

## Rename devices
update-source-proplist device_name device.description="new_name"
```

The default PulseAudio configuration needs to be included, otherwise the daemon will not start.
