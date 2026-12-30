---
title: "Steam/Game-specific troubleshooting: Games: Stardew Valley"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Stardew_Valley"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Stardew Valley

## Unable to move or input text

When in game, you are stuck in your bed as you cannot move your character or you cannot enter text into the input fields when starting a new game. This is a bug with the SDL2 lib bundled with the game.

Install [sdl2](https://aur.archlinux.org/packages/sdl2/) (AUR).

Modify this config line:

`~/.steam/steam/steamapps/common/Stardew\ Valley/MonoGame.Framework.dll.config`
```
<dllmap dll="SDL2.dll" os="linux" cpu="x86-64" target="./lib64/libSDL2-2.0.so.0"/>
```

To this (the period is removed at the beginning of target):

`~/.steam/steam/steamapps/common/Stardew\ Valley/MonoGame.Framework.dll.config`
```
<dllmap dll="SDL2.dll" os="linux" cpu="x86-64" target="/lib64/libSDL2-2.0.so.0"/>
```
