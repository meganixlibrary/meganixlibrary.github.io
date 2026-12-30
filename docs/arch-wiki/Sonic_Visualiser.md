---
title: "Sonic Visualiser"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Sonic_Visualiser"
license: "GFDL-1.3-or-later"
categories: ["Music"]
revision: 823974
updated: "2024-12-26"
---

# Sonic Visualiser

From <https://www.sonicvisualiser.org/>:

**Sonic Visualiser** is the first program you reach for when want to study a music recording closely. It's designed for musicologists, archivists, signal-processing researchers, and anyone else looking for a friendly way to look at what lies inside the audio file.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [sonic-visualiser](https://archlinux.org/packages/?name=sonic-visualiser) package.

## Known issues

### Play button does not play the track (No audio)

Sonic visualiser requires [PulseAudio](PulseAudio.md) to be set up to hear anything. For [ALSA](Advanced_Linux_Sound_Architecture.md)-only users, using [apulse](https://aur.archlinux.org/packages/apulse/) (AUR) as described in [Advanced Linux Sound Architecture#apulse](Advanced_Linux_Sound_Architecture.md#apulse) gets the audio working.

```
$ apulse sonic-visualiser
```

The terminal messages will still have `WARNING: AudioFactory::createCallbackIO: Failed to open JACK I/O`, but can be ignored. Audio should play with no issues.
