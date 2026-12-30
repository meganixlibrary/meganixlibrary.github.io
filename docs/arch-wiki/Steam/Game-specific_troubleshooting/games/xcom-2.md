---
title: "Steam/Game-specific troubleshooting: Games: XCOM 2"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#XCOM_2"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: XCOM 2

## Unable to start with steam native

Needs `libgconf-2.so.4` which is not available in arch repositories, loading it from steams runtime seems to work.

```
LD_PRELOAD="$HOME/.local/share/Steam/ubuntu12_32/steam-runtime/usr/lib/x86_64-linux-gnu/libgconf-2.so.4" %command%
```

## Unable to start needs command line launch option

If having `libgconf-2.so.4` in the game directory but the game still does not work put the following in the launch options.

```
LD_LIBRARY_PATH=./lib/x86_64/:../lib/x86_64/ %command% -allowconsole
```

If the above command on Steam does not work for you then its possible that this may work as an alternative.

```
LD_LIBRARY_PATH=/usr/lib:$HOME/.local/share/Steam/ubuntu12_32/steam-runtime/amd64/lib/x86_64-linux-gnu/:$HOME/.steam/steam/steamapps/common/XCOM\ 2/lib/x86_64/ %command%
```
