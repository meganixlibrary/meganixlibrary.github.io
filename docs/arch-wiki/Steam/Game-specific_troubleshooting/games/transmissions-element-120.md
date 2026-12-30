---
title: "Steam/Game-specific troubleshooting: Games: Transmissions: Element 120"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Transmissions:_Element_120"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Transmissions: Element 120

Dependencies:

- [lib32-libgcrypt15](https://aur.archlinux.org/packages/lib32-libgcrypt15/) (AUR)
- [lib32-libpng12](https://aur.archlinux.org/packages/lib32-libpng12/) (AUR)

## Troubleshooting

Make sure you have all libraries installed. Above the standard set required by Steam runtime, the game requires few additional ones. The typical error message that indicates that is

```
AppFramework : Unable to load module vguimatsurface.so!
```

To find missing dependencies go into the game directory and run:

```
LD_LIBRARY_PATH=bin ldd bin/vguimatsurface.so
```

Look for entries that say *not found*.
