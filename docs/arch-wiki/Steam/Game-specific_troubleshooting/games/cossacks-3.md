---
title: "Steam/Game-specific troubleshooting: Games: Cossacks 3"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Cossacks_3"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Cossacks 3

## No sound

Use the steam-runtime, e.g. set the [launch options](https://support.steampowered.com/kb_article.php?ref=1040-JWMT-2947) to:

```
~/.steam/root/ubuntu12_32/steam-runtime/run.sh %command%
```

## Flashing screen with primus

Set `PRIMUS_SYNC=2`in the launch options.
