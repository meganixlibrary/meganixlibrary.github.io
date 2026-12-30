---
title: "Steam/Game-specific troubleshooting: Games: Amnesia: Rebirth"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Amnesia:_Rebirth"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Amnesia: Rebirth

> **The factual accuracy of this article or section is disputed.** **Reason:** There should be no reason for rebooting, but some services might have to be (re)started. (Discuss in [Talk:Steam/Game-specific troubleshooting](https://wiki.archlinux.org/title/Talk:Steam/Game-specific_troubleshooting))

If you encounter a popup with `Fatal Error: Fmod could not be initialized!!` on startup which immediately closes the game and you are using [PipeWire](../../../PipeWire.md), [install](../../../Help/Reading.md#installation-of-packages) these packages if they are not already: [pulseaudio-alsa](https://archlinux.org/packages/?name=pulseaudio-alsa), [lib32-libpulse](https://archlinux.org/packages/?name=lib32-libpulse) and [lib32-alsa-plugins](https://archlinux.org/packages/?name=lib32-alsa-plugins). Reboot and re-open the game.
