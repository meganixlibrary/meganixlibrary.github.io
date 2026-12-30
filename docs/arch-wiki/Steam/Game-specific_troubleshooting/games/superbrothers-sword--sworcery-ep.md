---
title: "Steam/Game-specific troubleshooting: Games: Superbrothers: Sword & Sworcery EP"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Superbrothers:_Sword_&_Sworcery_EP"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Superbrothers: Sword & Sworcery EP

Dependencies:

- [lib32-glu](https://archlinux.org/packages/?name=lib32-glu)
- [lib32-libpulse](https://archlinux.org/packages/?name=lib32-libpulse) if you use PulseAudio

The game bundles an outdated version of libstdc++ which prevents the game from starting. [\[23\]](https://steamcommunity.com/app/204060/discussions/0/364039785161291413) The following can be observed when you run Steam and S&S from the terminal:

```
libGL error: unable to load driver: i965_dri.so
libGL error: driver pointer missing
libGL error: failed to load driver: i965
libGL error: unable to load driver: i965_dri.so
libGL error: driver pointer missing
libGL error: failed to load driver: i965
libGL error: unable to load driver: swrast_dri.so
libGL error: failed to load driver: swrast
```

To solve this problem remove `GAME/lib/libstdc++.so.6*`. After that the game will use the libstdc++ from Steam.
