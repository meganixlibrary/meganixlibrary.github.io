---
title: "Steam/Game-specific troubleshooting: Games: Company of Heroes 2"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Company_of_Heroes_2"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Company of Heroes 2

Make sure you have [lib32-gconf](https://aur.archlinux.org/packages/lib32-gconf/) (AUR) installed.

## Missing libpcre.so.3 and libidn.so.11

Like with [#Alien Isolation](alien-isolation.md) you need to symlink `/usr/lib/libpcre.so` to `GAME/lib/arch/libpcre.so.3`, as well as `/usr/lib/libidn.so` to `GAME/lib/arch/libidn.so.11`, otherwise the game will fail to start.
