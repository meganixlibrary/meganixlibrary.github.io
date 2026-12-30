---
title: "Steam/Game-specific troubleshooting: Games: Rome Total War Remastered"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Rome_Total_War_Remastered"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Rome Total War Remastered

## Slowness of loading screen for open-source drivers

[Install](../../../Help/Reading.md#installation-of-packages) [vulkan-swrast](https://archlinux.org/packages/?name=vulkan-swrast) and then change the renderer option in the game launcher to llvmpipe after a system restart.

Once done the loading screen scene would then be fixed and should load up as normal for open-source drivers.
