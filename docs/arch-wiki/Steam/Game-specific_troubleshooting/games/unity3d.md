---
title: "Steam/Game-specific troubleshooting: Games: Unity3D"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Unity3D"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Unity3D

Games based on the Unity3D engine, like *War For The Overworld* or *Pixel Piracy* may need the package [lsb-release](https://archlinux.org/packages/?name=lsb-release) to understand that they run on Linux and work properly.

## Locale settings

Games made in C# often have a problem with some locales (e.g. Russian, German) because developers do not specify locale-agnostic number formatting. This can result in some game screens loading only partially, problems with online features or other bugs.

> **The factual accuracy of this article or section is disputed.** **Reason:** Would this not be fixed with only setting `LC_NUMERIC`? (Discuss in [Talk:Steam/Game-specific troubleshooting](https://wiki.archlinux.org/title/Talk:Steam/Game-specific_troubleshooting))

To work around this, run the game with `LC_ALL=C.UTF-8`.

Affected games: *FORCED, Gone Home, Ichi, Nimble Quest, Syder Arcade*.

## Unity 5 sound problems

The sound system in Unity 5 changed and to be able to play games created with it you must most likely install and run [PulseAudio](../../../PulseAudio.md).

Another solution is to disable the Steam runtime: in the launch options for the game, write this: `LD_LIBRARY_PATH="" %command%`

Another solution is to prevent Unity from trying to use PulseAudio using [pulsenomore](https://aur.archlinux.org/packages/pulsenomore/) (AUR). Once it is installed, use the following as launch options :`/usr/bin/pulsenomore %command%`

Affected games: *Kerbal Space Program, SUPERHOT, ClusterTruck*

## Game launching on wrong monitor in fullscreen mode

Unity games that do not support monitor selection will most likely launch the game on a wrong monitor.

The problem is that Unity games write the default parameter `<pref name="UnitySelectMonitor" type="int">-1</pref>` to the game config file.

This will lead to the game launching on a non-primary monitor.

When changing to value into `<pref name="UnitySelectMonitor" type="int">0</pref>` for the according game, the game will start on the correct (primary) monitor.

A Unity game config file usually resides in `~/.config/unity3d/CompanyName/ProductName/prefs`.

Affected games: *Cities: Skylines, Tabletop Simulator, Assault Android Cactus, Wasteland 2, Tyranny, Beat Cop*.

Be aware that some games do not support setting that parameter, it will simply be ignored. This is the case for *Pillars of Eternity*, *Kentucky Route Zero*, *Sunless Sea*.

## Chinese/Japanese/Korean display bug

Install [wqy-microhei](https://archlinux.org/packages/?name=wqy-microhei) and [wqy-microhei-lite](https://archlinux.org/packages/?name=wqy-microhei-lite). Then

```
$ fc-cache -fv
```

## Game does not respond

Add the following line to your [launch options](../../../Steam.md#launch-options) :

```
SDL_DYNAMIC_API=/usr/lib/libSDL2-2.0.so %command%
```

## No window opens on Wayland

See [Unity3D#No window opens: Desktop is 0 x 0 @ 0 Hz](../../../Unity3D.md#no-window-opens-desktop-is-0-x-0--0-hz).
