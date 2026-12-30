---
title: "Steam/Game-specific troubleshooting: Games: Space Pirates and Zombies"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Space_Pirates_and_Zombies"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Space Pirates and Zombies

Requires [lib32-openal](https://aur.archlinux.org/packages/lib32-openal/) (AUR).

## No audio

Try running:

```
# mkdir -p /usr/lib/i386-linux-gnu/alsa-lib/
# ln -s /usr/lib32/alsa-lib/libasound_module_pcm_pulse.so /usr/lib/i386-linux-gnu/alsa-lib/
```

If that does not work, try tweaking `~/.alsoftrc` as proposed by the Steam community (Serious Sam 3: BFE uses OpenAL to output sound). If you are not using PulseAudio, you may want to write the following configuration:

`~/.alsoftrc`
```
[general]
drivers = alsa
[alsa]
device = default
capture = default
mmap = true
```
