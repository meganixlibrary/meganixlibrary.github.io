---
title: "Steam/Game-specific troubleshooting: Games: Warhammer 40,000: Dawn of War II"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Warhammer_40,000:_Dawn_of_War_II"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Warhammer 40,000: Dawn of War II

Dependencies:

- [alsa-lib](https://archlinux.org/packages/?name=alsa-lib)
- [librtmp0](https://aur.archlinux.org/packages/librtmp0/) (AUR)

The start script does not point to the right direction of `libasound.so.2`.

To fix it open `GAME/DawnOfWar2.sh` and replace the following lines:

```
HAS_LSB_RELEASE=$(command -v lsb_release)
if [ -n "${HAS_LSB_RELEASE}" ] && [ "$(lsb_release -c | cut -f2)" = "trusty" ]; then
	LD_PRELOAD_ADDITIONS="/usr/lib/x86_64-linux-gnu/libasound.so.2:${LD_PRELOAD_ADDITIONS}"
fi 
```

with:

```
LD_PRELOAD_ADDITIONS="/usr/lib64/libasound.so.2:${LD_PRELOAD_ADDITIONS}"
```
