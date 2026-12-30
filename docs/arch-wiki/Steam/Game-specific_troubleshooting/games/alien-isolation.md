---
title: "Steam/Game-specific troubleshooting: Games: Alien Isolation"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Alien_Isolation"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Alien Isolation

## Missing libpcre.so.3 and libidn.so.11

```
$ ln -s /usr/lib/libpcre.so 'GAME/lib/x86_64/libpcre.so.3'
$ ln -s /usr/lib/libidn.so 'GAME/lib/x86_64/libidn.so.11'
```

Append `./lib/x86_64` to your `LD_LIBRARY_PATH`.[\[4\]](https://steamcommunity.com/app/214490/discussions/0/154644705028020291/)

## Missing libcrypt.so.1

Install the package [libxcrypt-compat](https://archlinux.org/packages/?name=libxcrypt-compat). [\[5\]](https://github.com/FeralInteractive/ferallinuxscripts/issues/3)
