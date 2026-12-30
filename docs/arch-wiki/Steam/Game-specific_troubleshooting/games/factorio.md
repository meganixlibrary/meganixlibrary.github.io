---
title: "Steam/Game-specific troubleshooting: Games: Factorio"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Factorio"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Factorio

The game doesn't use NVIDIA graphics by default. To enable, add the following to the launch options:

```
__GLX_VENDOR_LIBRARY_NAME=nvidia __NV_PRIME_RENDER_OFFLOAD=1 %command%
```

See this [forum post](https://forums.factorio.com/viewtopic.php?t=116640).
