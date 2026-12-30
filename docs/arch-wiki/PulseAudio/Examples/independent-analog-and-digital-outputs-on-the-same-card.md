---
title: "PulseAudio/Examples: Independent analog and digital outputs on the same card"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PulseAudio/Examples#Independent_analog_and_digital_outputs_on_the_same_card"
license: "GFDL-1.3-or-later"
categories: ["Sound"]
revision: 858325
updated: "2025-12-21"
part_of: "PulseAudio/Examples.md"
---

# PulseAudio/Examples: Independent analog and digital outputs on the same card

> **This article or section is out of date.** **Reason:** The instructions need to be updated for latest PulseAudio. (Discuss in [Talk:PulseAudio/Examples#Having both speakers and headphones plugged in and switching in software on-the-fly](https://wiki.archlinux.org/title/Talk:PulseAudio/Examples#Having_both_speakers_and_headphones_plugged_in_and_switching_in_software_on-the-fly))

Sound cards may have both analog and digital (iec958) outputs. PulseAudio does not generate combined profiles by default, you can choose either digital or analog profiles.

The easiest way to make both outputs available is to add a combined profile to the end of default profile configuration file:

`/usr/share/pulseaudio/alsa-mixer/profile-sets/default.conf`
```
...
# Profile must be a '+' separated list of relevant mappings configured above
[Profile output:analog-stereo+output:iec958-stereo+input:analog-stereo]
# Human readable description
description = Analog and digital stereo output and analog stereo input
output-mappings = analog-stereo iec958-stereo
input-mappings = analog-stereo
```

This way a defined profile is added to the end of the list of available profiles.

Although this works, PulseAudio has a nasty habit of falling back to auto-generated profiles, so you may eventually need to set your card back to the combined profile. The best way to overcome this is by writing a custom configuration with disabled `auto-profiles`. Copy `default.conf` to `custom-profile.conf`, and edit it to suit your needs (this example is for stereo output/input):

`/usr/share/pulseaudio/alsa-mixer/profile-sets/custom-profile.conf`
```
[General]
auto-profiles = no # disable profile auto-generation
# Leave only relevant mappings:
[Mapping analog-stereo]
device-strings = front:%f
channel-map = left,right
paths-output = analog-output analog-output-lineout analog-output-speaker analog-output-headphones analog-output-headphones-2
paths-input = analog-input-front-mic analog-input-rear-mic analog-input-internal-mic analog-input-dock-mic analog-input analog-input-mic analog-input-linein analog-input-aux analog-input-video analog-input-tvtuner analog-input-fm analog-input-mic-line analog-input-headphone-mic analog-input-headset-mic
priority = 15

[Mapping iec958-stereo]
device-strings = iec958:%f
channel-map = left,right
paths-input = iec958-stereo-input
paths-output = iec958-stereo-output
priority = 5

[Profile output:analog-stereo+output:iec958-stereo+input:analog-stereo]
description = Analog and digital stereo output and analog stereo input
output-mappings = analog-stereo iec958-stereo
input-mappings = analog-stereo
skip-probe=yes # since you know what your sound card has, there is no need for checking which sinks are available
```

Now that you have your custom profile you need to tell PulseAudio to use it. This can be done by defining an [udev rule](../../Udev.md#introduction-to-udev-rules).

First get relevant information about your sound card:

`$ pactl list cards`
```
Card #0
        Name: alsa_card.pci-0000_00_1b.0
--- snip ---
        Properties:
--- snip ---
                device.vendor.id = "8086" # This is a 'vendor' attribute for udev rule
                device.product.id = "1c20" # This is a 'device' attribute for udev rule
```

Now create a configuration file:

`/usr/lib/udev/rules.d/91-pulseaudio-custom.rules`
```
SUBSYSTEM!="sound", GOTO="pulseaudio_end"
ACTION!="change", GOTO="pulseaudio_end"
KERNEL!="card*", GOTO="pulseaudio_end"

SUBSYSTEMS=="pci", ATTRS{vendor}=="0x8086", ATTRS{device}=="0x1c20", ENV{PULSE_PROFILE_SET}="custom-profile.conf"

LABEL="pulseaudio_end"
```

Now tell udev to reload sound subsystem `udevadm trigger -ssound` (as the root user) and restart PulseAudio. Your sound card should now use only the defined profile and have both analog and digital outputs available.
