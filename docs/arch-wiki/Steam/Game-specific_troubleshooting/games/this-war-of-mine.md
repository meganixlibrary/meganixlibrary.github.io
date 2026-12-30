---
title: "Steam/Game-specific troubleshooting: Games: This War of Mine"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#This_War_of_Mine"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: This War of Mine

## Game does not start

This happens because of an incompatibility with the newer version of `lib32-curl`. To fix the problem, set your [launch options](../../../Steam.md#launch-options) to:

```
LD_PRELOAD=./libcurl.so.4 %command%
```

## Sound glitches with Steam native

The bundled `libOpenAL` might not work correctly, try symlinking `/usr/lib32/libopenal.so` to `GAME/libOpenAL.so`.
