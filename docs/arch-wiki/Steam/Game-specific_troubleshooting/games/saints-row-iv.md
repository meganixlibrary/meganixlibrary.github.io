---
title: "Steam/Game-specific troubleshooting: Games: Saints Row IV"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Saints_Row_IV"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Saints Row IV

## Game fails to launch after update to new NVIDIA drivers

> **The factual accuracy of this article or section is disputed.** **Reason:** General settings not specific to this game (Discuss in [Talk:Steam/Game-specific troubleshooting](https://wiki.archlinux.org/title/Talk:Steam/Game-specific_troubleshooting))

Run the game with `/usr/lib32/libGLX_nvidia.so` appended to the `LD_PRELOAD`.

## Game causes GPU lockup with mesa drivers

Saints Rows IV can cause a GPU lockup when trying to play on certain AMD hardware using open source drivers: [Bug 93475](https://bugs.freedesktop.org/show_bug.cgi?id=93475).

A workaround is to run the game with `R600_DEBUG=nosb`.
