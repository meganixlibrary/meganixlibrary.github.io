---
title: "Steam/Game-specific troubleshooting: Games: ARK: Survival Evolved"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#ARK:_Survival_Evolved"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: ARK: Survival Evolved

## Game does not start, displays text window with unreadable text

Run the game with `MESA_GL_VERSION_OVERRIDE=4.0 MESA_GLSL_VERSION_OVERRIDE=400`.

## Gray water

Download the TheCenter map and copy `Water_DepthBlur_MIC.uasset` from that map into TheIsland as described [here](https://www.gamingonlinux.com/articles/heres-a-way-to-fix-the-broken-water-in-ark-survival-evolved-on-linux.10530) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2024-07-30—HTTP 404\].

Ragnarok uses TheIsland's texture, so the same procedure fixes the issue on Ragnarok as well.

## Segmentation fault on startup

Caused by the games packaged libopenal. Use system libopenal to solve the segfault by running the game with with `LD_PRELOAD=/usr/lib/libopenal.so.1`

## Crash on joining a game

Set steam to 'offline mode' and try again
