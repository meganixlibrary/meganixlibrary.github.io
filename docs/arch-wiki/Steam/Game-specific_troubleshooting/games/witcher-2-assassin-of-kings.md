---
title: "Steam/Game-specific troubleshooting: Games: Witcher 2: Assassin of Kings"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Witcher_2:_Assassin_of_Kings"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Witcher 2: Assassin of Kings

Dependencies:

- [lib32-gnutls](https://archlinux.org/packages/?name=lib32-gnutls)
- [lib32-libcurl-compat](https://archlinux.org/packages/?name=lib32-libcurl-compat)
- [lib32-libcurl-gnutls](https://archlinux.org/packages/?name=lib32-libcurl-gnutls)
- [lib32-sdl2_image](https://aur.archlinux.org/packages/lib32-sdl2_image/) (AUR)
- [lib32-sdl2](https://aur.archlinux.org/packages/lib32-sdl2/) (AUR)

## Game does not start

The game will not start with SDL set to use wayland. You can have only the game run in x11 by adding the following launch options in steam:

```
SDL_VIDEODRIVER=x11 %command%
```

If the game does not run, enable error messages:

```
$ LIBGL_DEBUG=verbose ./witcher2
```
