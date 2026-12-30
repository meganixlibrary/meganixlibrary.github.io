---
title: "Steam/Game-specific troubleshooting: Games: OneShot"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#OneShot"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: OneShot

## Game fails to start

This problem occurs because the game use outdated libraries. Go to the game directory and remove `libdrm.so.2`, `libGLdispatch.so.0`, `libstdc++.so.6`, `librt.so.1`, `libcrypt.so.1` and `libcrypto.so.1.1`. Those files usually have an equivalent already installed on the system.

## File \_\_\_\_\_\_\_ will not run

The executable \_\_\_\_\_\_\_ may fail when run from the Documents directory. It also exists in the game directory and will run from there.

## Game fails to start on Wayland

Run the game with `GDK_BACKEND=x11`.
