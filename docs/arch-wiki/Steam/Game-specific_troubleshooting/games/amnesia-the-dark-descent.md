---
title: "Steam/Game-specific troubleshooting: Games: Amnesia: The Dark Descent"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Amnesia:_The_Dark_Descent"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Amnesia: The Dark Descent

Dependencies: [\[6\]](https://steamcommunity.com/app/221410/discussions/0/864957183198111387/)

- [lib32-freealut](https://aur.archlinux.org/packages/lib32-freealut/) (AUR)
- [lib32-glu](https://archlinux.org/packages/?name=lib32-glu)
- [lib32-libxmu](https://archlinux.org/packages/?name=lib32-libxmu)
- [lib32-sdl_ttf](https://aur.archlinux.org/packages/lib32-sdl_ttf/) (AUR)

## Gamepad not working

The version of libSDL2 shipped with the game seems to be out-of-date and may not support your gamepad yet. Simply remove or rename `<install_dir>/game/lib64/libSDL2-2.0.so.0`, the linker will fall back to using the up-to-date version from `/usr/lib`.
