---
title: "Steam/Game-specific troubleshooting: Games: Multiwinia"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Multiwinia"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Multiwinia

Requires [lib32-openal](https://aur.archlinux.org/packages/lib32-openal/) (AUR).

## Crash on startup

If Multiwinia crashes on startup on X64 systems, force launching the 32-bit executable by replacing `GAME/run_steam.sh` with the following script:

```
#!/bin/sh
./multiwinia.bin.x86
```

See [\[20\]](https://steamcommunity.com/app/1530/discussions/0/864969481950542663/#c558746995160431396).
