---
title: "Steam/Game-specific troubleshooting: Games: Divinity: Original Sin - Enhanced Edition"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Divinity:_Original_Sin_-_Enhanced_Edition"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Divinity: Original Sin - Enhanced Edition

## Game does not start when using Bumblebee optirun or primusrun

Edit `GAME/runner.sh` to use primusrun:

```
LD_LIBRARY_PATH="." primusrun ./EoCApp
```

## Game does not work with mesa

It is a known bug and they have no intention of fixing it, see [the bug](https://bugs.freedesktop.org/show_bug.cgi?id=93551).

Workaround[\[17\]](https://www.gamingonlinux.com/articles/divinity-original-sin-may-soon-work-with-mesa-drivers.8867/comment_id=81524) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2024-07-30—HTTP 404\] (see [step by step guide](https://bugs.freedesktop.org/show_bug.cgi?id=93551#c46))

Get the following file: <https://bugs.freedesktop.org/attachment.cgi?id=125302> and rename it to `divos-hack.c`

Then execute:

```
$ gcc -s -O2 -shared -fPIC -o divos-hack.{so,c} -ldl
```

Copy the `divos-hack.so` to the *game* directory.

For GOG version, go to the said game directory and run Divinity with the following command:

```
$ allow_glsl_extension_directive_midshader=true LD_PRELOAD="divos-hack.so" ./runner.sh
```

For *steam*, open a console, change to the divinity directory with

```
$ cd ~/.steam/steam/steamapps/common/Divinity Original Sin Enhanced Edition
```

Launch steam and got o the preferences of the game, and open the "Set Launch Options" dialogue. There, put the following

```
allow_glsl_extension_directive_midshader=true LD_PRELOAD="divos-hack.so:$LD_PRELOAD" %command%
```

Then just start the game.
