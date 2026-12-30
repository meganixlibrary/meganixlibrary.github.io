---
title: "Steam/Game-specific troubleshooting: Games: Wizardry 6: Bane of the Cosmic Forge"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Wizardry_6:_Bane_of_the_Cosmic_Forge"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Wizardry 6: Bane of the Cosmic Forge

Requires [DOSBox](../../../DOSBox.md).

To fix the crash at start, open `GAME/dosbox_linux/launch_wizardry6.sh` and:

1. comment the line `export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:./libs`
2. change the beginning of the line starting with `exec ./dosbox` to `exec dosbox`
