---
title: "Steam/Game-specific troubleshooting: Games: 7 Days To Die"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#7_Days_To_Die"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: 7 Days To Die

If the game crashes on start, add the following to Steam launch options:

```
LD_PRELOAD="libpthread.so.0 libGL.so.1" __GL_THREADED_OPTIMIZATIONS=1 %command% -force-glcore
```

If the game does not recognize your screen's resolution, launch the game with **Game Launcher** and check the **Unity screen selector** option to correct the resolution. This will give you a GUI in which you can select the correct screen when the game is started.

> **Note:** The game tends to crash or disfunction in windowed mode. It may be advisable to run it in full screen mode.

If that does not help try running the game in **32-bit** mode by checking the respective option in the Game-engine in the launcher options.

It will help the game performance if the **GLCore** option is checked in launcher options.

> **Note:** The game does accept `.dll` mods if installing mods. However, this requires an override for your Proton prefix. Use Protontricks to access `winecfg` for the prefix 7 Days is using, go to libraries, and add *winhttp* as an override. This at least works for Harmony DLL mods.
