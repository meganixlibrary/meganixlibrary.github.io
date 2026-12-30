---
title: "Steam/Game-specific troubleshooting: Games: Pandora: First Contact"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Pandora:_First_Contact"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Pandora: First Contact

## Launch issue

If the game refuses to launch at start you will need to replace bundled libraries by those from the main system.

Replace the bundled files in the game binaries directory with symlinks to `libcurl.so.4.8.0`, `libcurl.so.4`, `libglfw.so.3.4` and `libglfw.so.3` from `/usr/lib/` to allow the game to launch as normal.

> **Note:** Some systems will not have [glfw](https://archlinux.org/packages/?name=glfw) pre-installed: you will need to [install](../../../Help/Reading.md#installation-of-packages) it, then the files will be available in `/usr/lib/`.
