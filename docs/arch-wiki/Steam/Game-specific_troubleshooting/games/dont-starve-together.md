---
title: "Steam/Game-specific troubleshooting: Games: Don't Starve Together"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Don't_Starve_Together"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Don't Starve Together

If you get a crash on start in `libX11.so.6.4.0`, the problem is likely a bug in SDL1.3. Unfortunately, DST is statically linked and we cannot use `LD_PRELOAD` to replace libSDL with something newer. The bug has been reported to the developer, but a possible workaround is [to patch `XGetICValues()` to not crash when it is incorrectly given a null parameter.](https://forums.kleientertainment.com/klei-bug-tracker/dont-starve-together/crash-on-startup-r32786/?do=findComment&comment=49731)
