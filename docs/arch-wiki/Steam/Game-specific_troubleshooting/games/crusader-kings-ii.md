---
title: "Steam/Game-specific troubleshooting: Games: Crusader Kings II"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Crusader_Kings_II"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Crusader Kings II

## No audio

SDL uses [PulseAudio](../../../PulseAudio.md) by default, so to use it with [ALSA](../../../Advanced_Linux_Sound_Architecture.md) you need to [set](../../../Environment_variables.md#graphical-environment) the `SDL_AUDIODRIVER=alsa` environment variable.

## Oddly sized starting window

You can make full screen mode the default by setting `fullscreen=yes` in `~/.paradoxinteractive/Crusader Kings II/settings.txt`.

## DLCs not detected

If the DLC tab in the launcher is not selectable, rename the `DLC` directory in the game directory to `dlc`.

## Game takes ages to start

If you are using a NVIDIA graphics card, make sure you have enabled the [DRM kernel mode setting](../../../NVIDIA.md#drm-kernel-mode-setting).

## Game does not start at all

If the game stopped launching after Patch 3.3 (when the game became 64-bit only), install [onetbb](https://archlinux.org/packages/?name=onetbb).
