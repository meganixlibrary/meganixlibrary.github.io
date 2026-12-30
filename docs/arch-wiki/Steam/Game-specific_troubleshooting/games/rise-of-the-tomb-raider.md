---
title: "Steam/Game-specific troubleshooting: Games: Rise of the Tomb Raider"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Rise_of_the_Tomb_Raider"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Rise of the Tomb Raider

Run in an X session.

## Game does not start

If running in X session is not available or is not preferred, another alternative is to create the script:

`/usr/local/bin/pulseaudio`
```
#!/bin/sh
exit 0
```

and make it [executable](../../../Help/Reading.md#make-executable).

After this the game was found to have loaded on Linux according to some game testers.
