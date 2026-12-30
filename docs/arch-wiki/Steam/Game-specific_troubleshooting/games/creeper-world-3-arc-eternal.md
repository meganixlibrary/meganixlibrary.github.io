---
title: "Steam/Game-specific troubleshooting: Games: Creeper World 3: Arc Eternal"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Creeper_World_3:_Arc_Eternal"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Creeper World 3: Arc Eternal

## Game does not start

> **The factual accuracy of this article or section is disputed.** **Reason:** Would this not be fixed by using native versions instead of the Steam runtime? (Discuss in [Talk:Steam/Game-specific troubleshooting](https://wiki.archlinux.org/title/Talk:Steam/Game-specific_troubleshooting))

Search for `Player.log` (might be in `~/.config/unity3d/Knuckle Cracker LLC/Creeper World 3/`).

If it says somewhere in `Player.log`:

```
FMOD failed to get number of drivers ... An error occured that was not supposed to.  Contact support.
```

Unity is probably having problem with some PulseAudio libraries.

Remove or rename all instances of libpulse-simple\* files in `/usr/lib`, `/usr/lib32`, `~/.steam/steam/ubuntu12_32/steam-runtime/i386/usr/lib/i386-linux-gnu/`, `~/.steam/steam/ubuntu12_32/steam-runtime/amd64/usr/lib/x86_64-linux-gnu/`.
