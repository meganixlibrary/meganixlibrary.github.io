---
title: "Steam/Game-specific troubleshooting: Games: War Thunder"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#War_Thunder"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: War Thunder

## No audio

If there is no audio after launching the game, install [pulseaudio-alsa](https://archlinux.org/packages/?name=pulseaudio-alsa).

## Blank screen

If having a green or blank screen on startup, run the game with `MESA_GL_VERSION_OVERRIDE=4.1COMPAT`. [\[27\]](https://forum.warthunder.com/index.php?/topic/267809-linux-potential-workaround-for-mesa-drivers-black-screen/) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2023-07-30—HTTP 404\] [\[28\]](http://forum.warthunder.com/index.php?search_term=0030709&app=core&module=search&do=search&fromMainBar=1&search_app=forums%3Aforum%3A920&sort_field=&sort_order=&search_in=posts) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2020-04-03—HTTP 404\]

## Launcher fails to auto-close

When running through Steam a startup option must be set or the War Thunder Launcher will not auto-close when the game exits. Doing so will prevent it from being reported as the running game on the Steam Community, and more importantly running up CPU and RAM usage in the background. Put `XMODIFIERS="" %command%` in the Launch Options/Parameters of War Thunder on Steam.
