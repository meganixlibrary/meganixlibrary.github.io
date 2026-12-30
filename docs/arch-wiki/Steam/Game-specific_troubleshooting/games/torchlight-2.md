---
title: "Steam/Game-specific troubleshooting: Games: Torchlight 2"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Torchlight_2"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Torchlight 2

## Libfreetype/libfontconfig Incompatibility

If you are experiencing issues with launching games such as Torchlight 2 or Civilization IV, it could be due to using a newer libfontconfig than the game currently supports.

Right click the game in Steam, and set the following as its launch option:

```
LD_PRELOAD=/usr/lib/libfreetype.so.6 %command%
```

then attempt launching the game.

Alternately, re-naming or deleting these 2 files will force it to use your system's libraries:

```
Torchlight 2/game/lib/libfreetype.so.6
Torchlight 2/game/lib64/libfreetype.so.6
```

## Locale incompatibility

Some users report that Torchlight 2 does not work if you do not have en_US.UTF8 in your locale.

Double check you have generated the locale needed in [Steam Installation Requirements](../../../Steam.md#installation).
