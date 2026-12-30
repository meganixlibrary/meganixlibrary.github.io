---
title: "Steam/Game-specific troubleshooting: Games: Borderlands: The Pre-Sequel"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Borderlands:_The_Pre-Sequel"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Borderlands: The Pre-Sequel

See [#Borderlands 2](borderlands-2.md).

## Keyboard not working

This can occur with certain window managers e.g. [dwm](../../../Dwm.md). Try a different [window manager](../../../Window_manager.md), or install [wmname](https://archlinux.org/packages/?name=wmname) and run:

```
$ wmname LG3D
```

see [Java#Impersonate another window manager](../../../Java.md#impersonate-another-window-manager) for more information.

## Not starting via Steam

If the game appears as *Running*, then syncs and closes when you launch it from Steam, try creating a `steam_appid.txt` in the game directory containing `261640`. This should resolve the issue and let you start the game directly from the game directory. If that does not work, try using the [steam-native-runtime](https://aur.archlinux.org/packages/steam-native-runtime/) (AUR).
