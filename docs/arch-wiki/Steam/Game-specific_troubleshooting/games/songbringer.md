---
title: "Steam/Game-specific troubleshooting: Games: Songbringer"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Songbringer"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Songbringer

## Launch error with Wayland

Install [glfw](https://archlinux.org/packages/?name=glfw) and run the game with `LD_PRELOAD=/usr/lib/libglfw.so.3`.
