---
title: "Steam/Game-specific troubleshooting: Games: Oxygen Not Included"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Oxygen_Not_Included"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Oxygen Not Included

## World generation hangs

This problem occurs with locales that use comas instead of dots to separate decimals.

Set launch options in steam to `LANG=C.UTF-8 %command%`.[\[21\]](https://steamcommunity.com/app/457140/discussions/3/1488866180617243731/#c1488866813753688864)

## Graphics errors, corruption and lines through tiles

This is a result of using the [Zink](../../../OpenGL.md#opengl-over-vulkan-zink) MESA driver. If you have this globally enabled, disable it specifically for this game and launch it normally.
