---
title: "Steam/Game-specific troubleshooting: Games: Patrick's Parabox"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Patrick's_Parabox"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Patrick's Parabox

## Blank Screen

Add the following to Steam launch options:

```
LD_PRELOAD=Patrick\'s\ Parabox_Data/Plugins/libfmodstudio.so %command%
```
