---
title: "Steam/Game-specific troubleshooting: Games: XCOM"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#XCOM"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: XCOM

Dependencies:

- [librtmp0](https://aur.archlinux.org/packages/librtmp0/) (AUR)
- [sdl2_image](https://archlinux.org/packages/?name=sdl2_image) (required to enable keyboard functionality in-game)

## Hangs on startup

If you are running a [hybrid graphics](../../../Hybrid_graphics.md) system, try:

```
__GL_THREADED_OPTIMIZATIONS=0 primusrun %command%
```

## Graphical glitches on Intel HD

XCOM: Enemy Unknown may not recognize the SDL2 shared libraries shipped with the Steam runtime. Check if the binary finds all required files and install missing packages if necessary ([sdl2](https://aur.archlinux.org/packages/sdl2/) (AUR) and [sdl2_image](https://archlinux.org/packages/?name=sdl2_image)).

```
ldd binaries/linux/game.x86_64 
```
