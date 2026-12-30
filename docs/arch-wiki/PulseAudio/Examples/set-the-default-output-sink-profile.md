---
title: "PulseAudio/Examples: Set the default output sink profile"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PulseAudio/Examples#Set_the_default_output_sink_profile"
license: "GFDL-1.3-or-later"
categories: ["Sound"]
revision: 858325
updated: "2025-12-21"
part_of: "PulseAudio/Examples.md"
---

# PulseAudio/Examples: Set the default output sink profile

Sometimes PulseAudio neglects to load the desired profile on start (e.g. a profile for having [#Independent analog and digital outputs on the same card](independent-analog-and-digital-outputs-on-the-same-card.md)). To change the default profile, append the following to `default.pa`:

`/etc/pulse/default.pa`
```
...
set-card-profile symbolic-name profile-name
```

> **Note:** You could also use `cardindex` instead of `symbolic-name`, but using `symbolic-name` ensures referencing the correct device. `cardindex` is dynamic, and changes when a new device is plugged in.

Find `symbolic-name` by running:

`$ pacmd list-cards`
```
3 card(s) available.
    index: 0
	name: <alsa_card.pci-0000_01_00.1>
	driver: <module-alsa-card.c>
	owner module: 6
        (...)

    index: 1
	name: <alsa_card.usb-Sony_Interactive_Entertainment_Wireless_Controller-00>
	driver: <module-alsa-card.c>
	owner module: 7
        (...)

    index: 2
	name: <alsa_card.pci-0000_00_14.2>
	driver: <module-alsa-card.c>
	owner module: 8
	(...)
```

For example, if you want to use the device with index number 2, its `symbolic-name` is `alsa_card.pci-0000_00_14.2`.

To find `profile-name`, set the desired profile manually (e.g. using [pavucontrol](https://archlinux.org/packages/?name=pavucontrol)), then run:

`$ pacmd list-cards | grep 'active profile'`
```
        active profile: <off>
	active profile: <off>
	active profile: <output:analog-stereo+output:iec958-stereo+input:analog-stereo>
```

In this case, `default.pa` should now be changed to this:

`/etc/pulse/default.pa`
```
...
set-card-profile alsa_card.pci-0000_00_14.2 output:analog-stereo+output:iec958-stereo+input:analog-stereo
```

You can test your configuration by running `pactl set-card-profile symbolic-name profile-name`.
