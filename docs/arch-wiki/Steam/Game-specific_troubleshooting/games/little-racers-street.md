---
title: "Steam/Game-specific troubleshooting: Games: Little Racers STREET"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Little_Racers_STREET"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Little Racers STREET

Install [sdl2_mixer](https://archlinux.org/packages/?name=sdl2_mixer).

Move/backup `GAME/lib64/libSDL2_mixer-2.0.so.0`.

Symlink `/usr/lib/libSDL2_mixer-2.0.so.0` to `GAME/lib64/libSDL2_mixer-2.0.so.0`.
