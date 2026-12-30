---
title: "Steam/Game-specific troubleshooting: Games: Celeste"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Celeste"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Celeste

## Steam overlay is missing text

Add the following [launch option](../../../Steam.md#launch-options) (as documented [in this issue](https://github.com/ValveSoftware/steam-for-linux/issues/7889#issuecomment-917554177)):

```
-gldevice:Vulkan
```
