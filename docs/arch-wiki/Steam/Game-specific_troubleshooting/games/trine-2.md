---
title: "Steam/Game-specific troubleshooting: Games: Trine 2"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Trine_2"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Trine 2

## Sound

> **The factual accuracy of this article or section is disputed.** **Reason:** General settings not specific to this game (Discuss in [Talk:Steam/Game-specific troubleshooting](https://wiki.archlinux.org/title/Talk:Steam/Game-specific_troubleshooting))

If sound plays choppy, try:

`/etc/openal/alsoft.conf`
```
drivers=pulse,alsa
frequency=48000
```

## Resolution

If the game resolution is wrong when using a dual monitor setup and you cannot see the whole window edit `~/.frozenbyte/Trine2/options.txt` and change the options `ForceFullscreenWidth` and `ForceFullscreenHeight` to the resolution of your monitor on which you want to play the game.
