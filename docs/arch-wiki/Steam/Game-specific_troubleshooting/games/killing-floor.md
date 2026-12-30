---
title: "Steam/Game-specific troubleshooting: Games: Killing Floor"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Killing_Floor"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Killing Floor

## Cannot change screen resolution

If trying to modify the resolution in-game crashes your desktop environment, edit `~/.killingfloor/System/KillingFloor.ini`:

```
[WinDrv.WindowsClient]
WindowedViewportX=width
WindowedViewportY=height
FullscreenViewportX=width
FullscreenViewportY=height
MenuViewportX=width
MenuViewportY=height

[SDLDrv.SDLClient]
WindowedViewportX=width
WindowedViewportY=height
FullscreenViewportX=width
FullscreenViewportY=height
MenuViewportX=width
MenuViewportY=height
```

## Windowed mode

Uncheck fullscreen in the options menu, and press `Ctrl+g` to stop mouse capturing.

## Stuttering sound

KillingFloor comes with its own OpenAL library `GAME/System/openal.so`.

Back it up, [install](../../../Help/Reading.md#installation-of-packages) [openal](https://archlinux.org/packages/?name=openal) or [lib32-openal](https://aur.archlinux.org/packages/lib32-openal/) (AUR) (if using a 64bit system).

Then symlink the installed system library (`/usr/lib32/libopenal.so.1` or `/usr/lib/libopenal.so.1`) to `openal.so`.
