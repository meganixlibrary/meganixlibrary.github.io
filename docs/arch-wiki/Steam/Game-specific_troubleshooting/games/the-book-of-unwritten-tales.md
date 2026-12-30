---
title: "Steam/Game-specific troubleshooting: Games: The Book of Unwritten Tales"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#The_Book_of_Unwritten_Tales"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: The Book of Unwritten Tales

Dependencies:

- [lib32-jasper](https://aur.archlinux.org/packages/lib32-jasper/) (AUR)
- [lib32-libxaw](https://aur.archlinux.org/packages/lib32-libxaw/) (AUR) \[[broken link](https://wiki.archlinux.org/title/Help:Procedures#Fix_broken_package_links): package not found\]

If the game does not start, uncheck: *Properties > Enable Steam Community In-Game*.

The game is known to segfault when opening the settings and possibly during or before playing. A workaround from the [Steam discussions](https://steamcommunity.com/app/221410/discussions/3/846939071081758230/#p2) is to replace the game's `RenderSystem_GL.so` with one from Debian's repositories. To do that download [this deb file](https://launchpad.net/ubuntu/+archive/primary/+files/libogre-1.7.4_1.7.4-3_i386.deb), and extract it with [dpkg](https://archlinux.org/packages/?name=dpkg):

```
$ dpkg -x libogre-*.deb outdir
```

Now replace `GAME/lib/32/RenderSystem_GL.so` with the one extracted from the `.deb` package.
