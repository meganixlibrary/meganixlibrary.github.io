---
title: "Steam/Game-specific troubleshooting: Games: Saints Row: The Third"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Saints_Row:_The_Third"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Saints Row: The Third

## Impossible to save custom display settings

Although game settings menu allows to choose custom display settings, the game may have problems saving them.

In such case, adjust these settings manually in the game's configuration file `~/.local/share/Steam/steamapps/common/Saints Row the Third/display.ini`.

The comments in this file explain well all the settings and acceptable values.

## Incorrect screen resolution in game

This can occur when game is launched in a multi-head environment, with some monitors rotated, etc., so the game detects available screen resolutions incorrectly.

In such case, adjust `ResolutionWidth` and `ResolutionHeight` options in the `display.ini` file. Also, one must set option `VerifyResolution = false`.
