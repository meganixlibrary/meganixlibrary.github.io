---
title: "Steam/Game-specific troubleshooting: Games: BioShock Infinite"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#BioShock_Infinite"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: BioShock Infinite

## Game launching on wrong monitor in fullscreen mode

Add the following launch option:

```
--eon_force_display=1
```

Various more fixes and tweaks can be found [here](https://pcgamingwiki.com/wiki/BioShock_Infinite)

## Audio crackling

Change the launch options to

```
PULSE_LATENCY_MSEC=60 %command%
```

Discussion on the variable can be found in [Proton issue #1209](https://github.com/ValveSoftware/Proton/issues/1209). Lower values maintain lower audio latency but crackling may still occur; higher values are more likely to eliminate crackling but allow for higher audio latency.
