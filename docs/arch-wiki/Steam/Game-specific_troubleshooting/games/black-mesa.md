---
title: "Steam/Game-specific troubleshooting: Games: Black Mesa"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Black_Mesa"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Black Mesa

If the game have crashing on start, install [lib32-gperftools](https://aur.archlinux.org/packages/lib32-gperftools/) (AUR) for 32bit version of `libtcmalloc_minimal.so.4` which is needed [Source](https://steamcommunity.com/app/362890/discussions/1/340412628175324858/?ctp=7).

Also add this to the game's launch command line in Steam's preferences:

```
%command% -oldgameui
```
