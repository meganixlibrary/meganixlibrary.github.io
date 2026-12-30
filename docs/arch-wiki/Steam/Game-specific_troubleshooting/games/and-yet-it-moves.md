---
title: "Steam/Game-specific troubleshooting: Games: And Yet It Moves"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#And_Yet_It_Moves"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: And Yet It Moves

Dependencies:

- [lib32-libjpeg6-turbo](https://aur.archlinux.org/packages/lib32-libjpeg6-turbo/) (AUR)
- [lib32-libpng12](https://aur.archlinux.org/packages/lib32-libpng12/) (AUR)
- [lib32-libtheora](https://aur.archlinux.org/packages/lib32-libtheora/) (AUR)
- [lib32-libtiff4](https://aur.archlinux.org/packages/lib32-libtiff4/) (AUR)

## Game does not start

When the game refuses to launch and prints one of the following error messages:

```
readlink: extra operand ‘Yet’
Try 'readlink --help' for more information.
```

```
This script must be run as a user with write priviledges to game directory.
```

Open `GAME/AndYetItMovesSteam.sh` and surround `${BASH_SOURCE[0]}` in the following line with double quotes.

```
ayim_dir="$(dirname "$(readlink -f ${BASH_SOURCE[0]})")"
```
