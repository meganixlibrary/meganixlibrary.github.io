---
title: "Steam/Game-specific troubleshooting: Games: Mount & Blade: Warband"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Mount_&_Blade:_Warband"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Mount & Blade: Warband

## Segmentation fault (core dumped) with Wayland

Use [Xorg](../../../Xorg.md) instead, or force the session to use `xcb` as `QT_QPA_PLATFORM`.

## DLC chooser

Requires building [qt5-tools](https://archlinux.org/packages/?name=qt5-tools).

## Crash on startup

Set launch options to:

```
LD_LIBRARY_PATH="." %command%
```
