---
title: "Steam/Game-specific troubleshooting: Games: Civilization V"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Civilization_V"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Civilization V

Run the game with `LD_PRELOAD=/usr/lib32/libopenal.so.1 %command%`.[\[7\]](https://steamcommunity.com/app/8930/discussions/0/1621726179576099775/) If `libopenal.so.1` is not in `/usr/lib32`, you may need to install [lib32-openal](https://aur.archlinux.org/packages/lib32-openal/) (AUR) after making sure [multilib](https://wiki.archlinux.org/title/Official_repositories#multilib) is enabled.

For old versions of PulseAudio (\<12.0), use `LD_PRELOAD='./libcxxrt.so:/usr/$LIB/libstdc++.so.6:/usr/lib32/libopenal.so.1' %command%`.[\[8\]](https://github.com/ValveSoftware/steam-for-linux/issues/4379)

If you are experiencing heavy lag (less than 1fps) or the game crashes on startup, try adding the following paths to LD_PRELOAD: `'/usr/$LIB/libgcc_s.so.1 /usr/$LIB/libxcb.so.1 /usr/$LIB/libgpg-error.so ./libcxxrt.so /usr/lib32/libstdc++.so.6 /usr/lib32/libopenal.so.1'`.[\[9\]](https://forum.manjaro.org/t/civ-v-wont-launch-after-update/10825/6) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2021-05-17—HTTP 404\]

## Stuttering sound with PulseAudio

See [PulseAudio/Troubleshooting#Laggy sound](../../../PulseAudio/Troubleshooting.md#laggy-sound).

## Segfault with high core count CPU

The Linux port of Civ V experiences a bug which induces segfaults when running on a CPU with >8 logical cores. This includes many common CPUs, especially Ryzen 7 and i7 series parts. To diagnose this problem, check the output of dmesg:

```
# journalctl -k | grep -E "Civ5XP.*segfault"
```

One solution is to run `taskset -c 0-7 steam steam://rungameid/8930`, which limits the number of cores that the game can access[\[10\]](https://steamcommunity.com/app/8930/discussions/0/1693788384127278334/). It is convenient to run this in the launch options:

```
LD_PRELOAD=/usr/lib32/libopenal.so.1 taskset -c 0-7 %command%
```

Another solution is to set `MaxSimultaneousThreads` to `16` in `config.ini`, which is stored in the game directory.[\[11\]](https://www.reddit.com/r/civ5/comments/5z77jr/game_crashes_randomly_on_linux_amd_ryzen/)

## Game crashes after intro video with "Unable to load texture (LoadingBaseGame.dds)" / configuration reset at startup

The issue is a result of the game calling some file in a case-insensitive manner.

The solution is either to install the game on a case-insensitive file system like VFAT, or on a mount point for [ciopfs](https://aur.archlinux.org/packages/ciopfs/) (AUR).

It is not enough the game is in a case-insensitive filesystem, but also the configuration/data directory at "~/.local/share/Aspyr/Sid Meier's Civilization 5" needs to be in a case-insensitive filesystem or mount point. If the data directory is in a case-sensitive filesystem, the game will not work correctly and symptoms such as configuration getting constantly reset can be observed.

## Steam Overlay not working

An invisible Steam Overlay can be fixed by preloading the overlay renderer in the launch options:

```
LD_PRELOAD='/home/username/.local/share/Steam/ubuntu12_32/gameoverlayrenderer.so' %command%
```

## Crashes during \_\_memcpy_ssse3

This appears to be a memory alignment bug that can be corrected by compiling the libraries with `-mstackrealign`. GDB can also be used to run it as-is with the following launch options:

```
LD_PRELOAD=/usr/lib/libcurl.so.4 /bin/gdb -windows -batch -return-child-result -nx -eval-command="run" -exec=%command%
```
