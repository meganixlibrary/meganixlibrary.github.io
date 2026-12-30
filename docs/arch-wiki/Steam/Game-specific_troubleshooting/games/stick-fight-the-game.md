---
title: "Steam/Game-specific troubleshooting: Games: Stick Fight: The Game"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Stick_Fight:_The_Game"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Stick Fight: The Game

If the game does not launch, try appending `PROTON_USE_WINED3D=1 %command%` to force using WINE direct3D. To do this you must have [wine](https://archlinux.org/packages/?name=wine) installed.
