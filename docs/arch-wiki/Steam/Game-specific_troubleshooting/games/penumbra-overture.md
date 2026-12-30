---
title: "Steam/Game-specific troubleshooting: Games: Penumbra: Overture"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Penumbra:_Overture"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Penumbra: Overture

Dependencies:

- [lib32-glu](https://archlinux.org/packages/?name=lib32-glu)
- [lib32-libvorbis](https://archlinux.org/packages/?name=lib32-libvorbis)
- [lib32-libxft](https://archlinux.org/packages/?name=lib32-libxft)
- [lib32-openal](https://aur.archlinux.org/packages/lib32-openal/) (AUR)
- [lib32-sdl_image](https://aur.archlinux.org/packages/lib32-sdl_image/) (AUR)
- [lib32-sdl_ttf](https://aur.archlinux.org/packages/lib32-sdl_ttf/) (AUR)

## Windowed mode

There is no in-game option to change to the windowed mode, you will have to edit `~/.frictionalgames/Penumbra/Overture/settings.cfg` to activate it.

Find `FullScreen="true"` and change it to `FullScreen="false"`, after this the game should start in windowed mode.
