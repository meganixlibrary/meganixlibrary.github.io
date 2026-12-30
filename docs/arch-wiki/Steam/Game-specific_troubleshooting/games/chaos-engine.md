---
title: "Steam/Game-specific troubleshooting: Games: Chaos Engine"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Chaos_Engine"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Chaos Engine

Set your [launch options](../../../Steam.md#launch-options) to:

```
LD_PRELOAD="/usr/lib32/libpng16.so.16" %command%
```

If such error is seen in terminal output of steam-native:

```
/home/username/.local/share/Steam/steamapps/common/Chaos engine/TheChaosEngineSteam: /home/username/.local/share/Steam/steamapps/common/Chaos engine/lib/libz.so.1: version `ZLIB_1.2.9' not found (required by /usr/lib32/libpng16.so.16)
/home/username/.local/share/Steam/steamapps/common/Chaos engine/TheChaosEngineSteam: /home/username/.local/share/Steam/steamapps/common/Chaos engine/lib/libz.so.1: version `ZLIB_1.2.3.4' not found (required by /usr/lib32/libpng16.so.16)
```

Then link the system libz.so:

```
$ cd ~/.local/share/Steam/steamapps/common/Chaos\ engine/lib
$ mv libz.so.1 libz.so.1.old
$ ln -s /lib/libz.so.1
```
