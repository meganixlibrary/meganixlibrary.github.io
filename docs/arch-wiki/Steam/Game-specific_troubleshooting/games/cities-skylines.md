---
title: "Steam/Game-specific troubleshooting: Games: Cities Skylines"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Cities_Skylines"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Cities Skylines

## Game not starting

If you set `ELECTRON_OZONE_PLATFORM_HINT=auto` [environment variables](../../../Environment_variables.md) globally, because you want to switch all your [Electron](../../../Electron.md) apps use [Wayland](../../../Wayland.md) natively, you should know that the game launcher of Cities Skylines currently is [Electron](../../../Electron.md)-based and compiled as [x11](../../../Xorg.md)-only, without [Wayland](../../../Wayland.md) support. So it will crashed when you try to start it. As workaround you should set `ELECTRON_OZONE_PLATFORM_HINT=x11 %command%` to the [Steam](../../../Steam.md)'s command line for this game. So the game will work using [Xwayland](../../../Wayland.md#xwayland).

If you set `$XDG_DATA_HOME` to something other than `$HOME/.local/share`, Cities Skylines will put some files in `$XDG_DATA_HOME/Paradox Interactive` and some hard-coded in `~/.local/share/Paradox Interactive`. Unset the variable to fix this issue.

## Textures not rendering properly

Run the game with `UNITY_DISABLE_GRAPHICS_DRIVER_WORKAROUNDS=yes`.

## Game crashes in loading screen when Node Controller or Intersection Marking tool are enabled in Content Manager

If the game crashes with one or both of the above mods enabled when loading a save or starting a new game but works fine with both mods disabled, install [mono](https://archlinux.org/packages/?name=mono).
