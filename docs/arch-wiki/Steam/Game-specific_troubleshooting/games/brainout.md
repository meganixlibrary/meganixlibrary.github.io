---
title: "Steam/Game-specific troubleshooting: Games: BRAIN/OUT"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#BRAIN/OUT"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: BRAIN/OUT

If the game does not start with error message saying "invalid app configuration". Go to the game directory:

```
$ cd ~/.steam/steam/steamapps/common/BrainOut/
```

Run the game directly:

```
$ java -jar brainout-steam.jar
```

You need to have steam running in the background.
