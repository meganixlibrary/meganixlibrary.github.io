---
title: "Steam/Game-specific troubleshooting: Games: Crypt of the NecroDancer"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Crypt_of_the_NecroDancer"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Crypt of the NecroDancer

## Crashes after splash screen

The following error occurs if launching Steam from the terminal.

```
FMOD ERROR: UpdateFMOD SystemUpdate: This command failed because System::init or System::setDriver was not called.
```

This error is solved by installing [pulseaudio-alsa](https://archlinux.org/packages/?name=pulseaudio-alsa).

## Game does not launch at all (Wayland)

On Wayland, it is currently (as of May 2024) necessary to add `SDL_VIDEODRIVER=x11` to your launch options. If you have not added any launch options, also add `%command%` at the end of your launch options. Game should launch normally.
