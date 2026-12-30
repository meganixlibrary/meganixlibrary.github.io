---
title: "Steam/Game-specific troubleshooting: Games: Game Dev Tycoon"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Game_Dev_Tycoon"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Game Dev Tycoon

## Game does not start

You might get an error about missing `libudev.so.0`.

Run the game with `LD_PRELOAD=/usr/lib/libudev.so.1`.
