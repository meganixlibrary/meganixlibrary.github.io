---
title: "Steam/Game-specific troubleshooting: Games: Imperator: Rome"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Imperator:_Rome"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Imperator: Rome

Paradox Launcher freezes or crashes after start. Set your launch options to:

```
LD_PRELOAD=/usr/lib/libc.so.6 %command%
```

If the screen freezes every ~3 seconds, run:

```
# chmod o-rx /dev/input/
```

After playing, undo it with:

```
# chmod o+rx /dev/input/
```
