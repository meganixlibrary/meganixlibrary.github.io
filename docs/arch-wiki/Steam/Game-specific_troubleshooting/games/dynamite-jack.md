---
title: "Steam/Game-specific troubleshooting: Games: Dynamite Jack"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Dynamite_Jack"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Dynamite Jack

Requires [lib32-sdl](https://aur.archlinux.org/packages/lib32-sdl/) (AUR).

## Sound Issues

When running on 64-bit Arch Linux, there may be "pops and hisses" when running Dynamite Jack. This could be caused by not having `STEAM_RUNTIME=0` set. (However, even with `STEAM_RUNTIME=0` set, the game may still sometimes start with this issue. Exiting and restarting the game seems to make the problem go away.)

## Game does not start

If running steam with the `STEAM_RUNTIME=0`, Dynamite Jack may have a problem starting. Check the steam error messages for this message:

```
/home/username/.steam/root/steamapps/common/Dynamite Jack/bin/main: error while loading shared libraries: libSDL-1.2.so.0: cannot open shared object file: No such file or directory
```

Install [lib32-sdl](https://aur.archlinux.org/packages/lib32-sdl/) (AUR) from [multilib](https://wiki.archlinux.org/title/Official_repositories#multilib) and Dynamite Jack should start up.
