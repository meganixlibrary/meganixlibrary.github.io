---
title: "ProjectM"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/ProjectM"
license: "GFDL-1.3-or-later"
categories: ["Music"]
revision: 826214
updated: "2025-02-01"
---

# ProjectM

[ProjectM](https://projectm.sourceforge.net/) is an open source music visualizer based on the Milkdrop plugin for Windows/Winamp. It now has a Qt GUI that can visualize your audio output through either JACK or PulseAudio, in addition to a [libvisual](https://aur.archlinux.org/packages/libvisual/) (AUR) component. This article currently focuses on the PulseAudio standalone GUI.

## Installation

[Install](Help/Reading.md#installation-of-packages) [projectm-pulseaudio](https://archlinux.org/packages/?name=projectm-pulseaudio).

## Run

Once everything is installed just do the following from the command line:

```
$ projectM-pulseaudio
```

Controls (these are listed in the menu under "hotkeys":

```
m - brings up a menu
f - toggles fullscreen on/off
l - "locks" to a particular preset
y - toggles shuffle mode
n - next preset
p - previous preset
r - selects random preset
F1 - Help menu
F2 - Toggles song title on/off (does not work in libvisual or pulseaudio as far as I can tell)
F3 - Toggle preset name on/off
F4 - Toggle rendering info on/off
F5 - Shows fps
```

## Troubleshooting

The first [PulseAudio](PulseAudio.md) sound output device is used from the list shown by the command

```
$ pacmd list-sources
```

If this is not the device you want to use, the easiest thing to do is to press `m` to bring up the menu, then *Settings > Pulse Audio Settings*. Uncheck the checkbox at the bottom which says "Try first available playback monitor," then select the correct device. Most likely it is one which ends in ".monitor" (if you want the visualizer to visualize what's being output/played).

Some information on usage and configuration can be found in the [ProjectM FAQ](https://sourceforge.net/apps/trac/projectm/wiki/Frequently%20Asked%20Questions)

Otherwise a good place to ask question are the projectM [help forums on Sourceforge](https://sourceforge.net/projects/projectm/forums/forum/358774/).
