---
title: "Steam/Game-specific troubleshooting: Games: Slay the Spire"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Slay_the_Spire"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Slay the Spire

If the game does not start or crashes at startup, install [xorg-xrandr](https://archlinux.org/packages/?name=xorg-xrandr).

If the game crashes with the xrandr stacktrace:

```
Caused by: java.lang.ArrayIndexOutOfBoundsException: 0
at org.lwjgl.opengl.XRandR.findPrimary(XRandR.java:326)
at org.lwjgl.opengl.XRandR.ScreentoDisplayMode(XRandR.java:315)
```

It is likely due to a [known bug in LWJGL](https://github.com/LWJGL/lwjgl/issues/112#issuecomment-291598776). The workaround is to change the xrandr configuration to only contain the resolution (For example: `2560x1440_60.00` should become `2560x1440`.

If the game does not move sink input, you can edit the following file to allow sink moves:

`~/.alsoftrc`
```
[pulse]
allow-moves=yes
```
