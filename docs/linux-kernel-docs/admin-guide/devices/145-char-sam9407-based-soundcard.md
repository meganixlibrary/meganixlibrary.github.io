---
title: "Linux allocated devices (4.x+ version): 145 char: SAM9407-based soundcard"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=145%20char,-SAM9407%2Dbased"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 145 char: SAM9407-based soundcard

```
145 char       SAM9407-based soundcard
                 0 = /dev/sam0_mixer
                 1 = /dev/sam0_sequencer
                 2 = /dev/sam0_midi00
                 3 = /dev/sam0_dsp
                 4 = /dev/sam0_audio
                 6 = /dev/sam0_sndstat
                18 = /dev/sam0_midi01
                34 = /dev/sam0_midi02
                50 = /dev/sam0_midi03
                64 = /dev/sam1_mixer
                   ...
               128 = /dev/sam2_mixer
                   ...
               192 = /dev/sam3_mixer
                   ...

               Device functions match OSS, but offer a number of
               addons, which are sam9407 specific.  OSS can be
               operated simultaneously, taking care of the codec.
```
