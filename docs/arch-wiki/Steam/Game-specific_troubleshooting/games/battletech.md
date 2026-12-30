---
title: "Steam/Game-specific troubleshooting: Games: BATTLETECH"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#BATTLETECH"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: BATTLETECH

## Game freezes after opening studio credits (opening cinematic does not play)

Try installing [libbsd](https://archlinux.org/packages/?name=libbsd) (as suggested in the [Paradox forums](https://forum.paradoxplaza.com/forum/threads/battletech-black-screen-after-initial-credit-logos-linux.1312273/post-26187776)).

## Game does not start

Try deleting `BATTLETECH/BattleTech_Data/plugins/x86_64/libc.so.6`, this should make the game run again.
