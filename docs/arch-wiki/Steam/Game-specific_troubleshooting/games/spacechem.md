---
title: "Steam/Game-specific troubleshooting: Games: Spacechem"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Spacechem"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Spacechem

Dependencies:

- [lib32-sdl_mixer](https://aur.archlinux.org/packages/lib32-sdl_mixer/) (AUR)
- [lib32-sdl_image](https://aur.archlinux.org/packages/lib32-sdl_image/) (AUR)
- [lib32-sqlite](https://archlinux.org/packages/?name=lib32-sqlite)

## Game crash

The shipped x86 version of Spacechem does not work on x64 with the game's own libSDL\* files, and crashes with some strange output.

To solve this just remove the three files `libSDL-1.2.so.0`, `libSDL_image-1.2.so.0`, `libSDL_mixer-1.2.so.0` from the game directory.
