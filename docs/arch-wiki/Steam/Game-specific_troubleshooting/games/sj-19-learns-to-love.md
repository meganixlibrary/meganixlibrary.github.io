---
title: "Steam/Game-specific troubleshooting: Games: SJ-19 Learns to Love"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#SJ-19_Learns_to_Love"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: SJ-19 Learns to Love

If the game crashes at startup with this error in Steam's output:

```
/home/username/.local/share/Steam/steamapps/common/SJ-19 Learns To Love/sj-19-linux/sj-19-learns-to-love.x86_64: error while loading shared libraries: libsteam_api.so: cannot open shared object file: No such file or directory
```

Right click the game in steam, select Properties, and set this in Launch Options:

```
LD_LIBRARY_PATH=./sj-19-linux %command%
```
