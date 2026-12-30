---
title: "Steam/Game-specific troubleshooting: Games: The Inner World"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#The_Inner_World"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: The Inner World

Requires [java-commons-codec](https://aur.archlinux.org/packages/java-commons-codec/) (AUR) for sound support.

## Bringing up the inventory or main menu

Hold the tab key.

### Cutscenes

The game has cutscenes. It starts directly with a cutscene before you start the actual game in the backyard. To see these cutscenes you need to use Oracle's [Java](../../../Java.md) instead of the OpenJDK.

Furthermore you need the package [ffmpeg-compat-55](https://aur.archlinux.org/packages/ffmpeg-compat-55/) (AUR).

There seem to be problems with the Steam overlay. Try to run the game directly with `GAME/TIW_start.sh`.

Note that cutscenes open in a new window. So pay attention to that and switch to the new window to enjoy the movies.

See the [Steam Forums](https://steamcommunity.com/app/251430/discussions/0/611701360817206606/#c611701360827509770) for details.
