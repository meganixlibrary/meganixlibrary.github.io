---
title: "Steam/Game-specific troubleshooting: Games: Transistor"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Transistor"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Transistor

## Crash on launch / FMOD binding crash / audio issues

Run the game with:

```
LD_PRELOAD='/usr/lib/libstdc++.so.6:/usr/lib/libgcc_s.so.1:/usr/lib/libxcb.so.1:/usr/lib/libasound.so.2'
```

Otherwise, run the game via shell and set up proper audio device for FMOD, as discussed in [\[24\]](https://steamcommunity.com/app/237930/discussions/2/620695877176333955/).

Also, check out this thread [\[25\]](https://steamcommunity.com/app/237930/discussions/2/492378265893557247/).

## Game does not start on Wayland

The game will not start with SDL set to use Wayland. You can have only the game run in X11 by adding the following launch options in Steam:

```
SDL_VIDEODRIVER=x11 %command%
```
