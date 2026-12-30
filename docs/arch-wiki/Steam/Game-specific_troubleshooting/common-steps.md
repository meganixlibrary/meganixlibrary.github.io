---
title: "Steam/Game-specific troubleshooting: Common steps"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Common_steps"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting.md"
---

# Steam/Game-specific troubleshooting: Common steps

## OpenSSL 1.0 setup

> **This article or section is out of date.** **Reason:** The linked bug report is from 2017, are there still games affected? (Discuss in [Talk:Steam/Game-specific troubleshooting](https://wiki.archlinux.org/title/Talk:Steam/Game-specific_troubleshooting))

Some Steam games are built against OpenSSL 1.0. ([FS#53618](https://bugs.archlinux.org/task/53618))

Install [lib32-openssl-1.0](https://aur.archlinux.org/packages/lib32-openssl-1.0/) (AUR) and run the game with `LD_LIBRARY_PATH=/usr/lib/openssl-1.0`.

## Missing libcurl.so.4 or version CURL_OPENSSL_3 not found

[Install](../../Help/Reading.md#installation-of-packages) [lib32-libcurl-compat](https://archlinux.org/packages/?name=lib32-libcurl-compat) and run the game with `LD_PRELOAD=libcurl.so.3`.

## Steam Link

Currently Steam Link does not work with Wayland. You will only see a blank screen or even flickering when connecting to a Steam host running on Wayland. So you have to disable Wayland, for example:

`/etc/gdm/custom.conf`
```
WaylandEnable=false
```

And restart the login manager before continuing.

## Squares or invisible symbols, special characters and cyrillic letters in Source-based games

Any special character may produce a square or an empty space mark in the game, main menu and game console. In practice, any characters other than latin ones are not working. The problem is that `Bitstream Vera Sans` is configured as the system primary default font for latin sans-serif fonts.

First, make sure that per-user font customization files are enabled, i.e. the following file exist:

```
/etc/fonts/conf.d/50-user.conf
```

Next, create `fonts.conf` file in your fontconfig directory with the following content or if the file already exist, append only the alias section to the file:

`~/.config/fontconfig/fonts.conf`
```
<?xml version="1.0"?>
<!DOCTYPE fontconfig SYSTEM "fonts.dtd">
<fontconfig>
 <alias>
  <family>sans-serif</family>
   <prefer>
    <family>DejaVu Sans</family>
    <family>Verdana</family>
    <family>Arial</family>
    <family>Albany AMT</family>
    <family>Luxi Sans</family>
    <family>Nimbus Sans L</family>
    <family>Nimbus Sans</family>
    <family>Helvetica</family>
    <family>Lucida Sans Unicode</family>
    <family>BPG Glaho International</family> 
    <family>Tahoma</family> 
   </prefer>
 </alias>
</fontconfig>
```

## PipeWire & FMOD

If you are using PipeWire and do not have any sound in games utilising FMOD as an audio backend then you may require [pipewire-alsa](https://archlinux.org/packages/?name=pipewire-alsa). Such games include Project Zomboid, Don't Starve, and Unrailed.

You will see similar to the following in your logs if this affects you.

```
[00:00:01]: FMOD Error: An invalid object handle was used.
[00:00:10]: FMOD Error: Can't play event dontstarve/HUD/click_mouseover: An invalid object handle was used.
```

## tcmalloc.cc error in Source 1 games

If games such as like Counter-Strike Source, Portal, Team Fortress 2 crash at startup with the following error:

```
src/tcmalloc.cc:278] Attempt to free invalid pointer 0x9e13ad0
~/.local/share/Steam/steamapps/common/Team Fortress 2/hl2.sh: line 72:  6280 Aborted                 (core dumped) ${GAME_DEBUGGER} "${GAMEROOT}"/${GAMEEXE} "$@"
```

Install [lib32-gperftools](https://aur.archlinux.org/packages/lib32-gperftools/) (AUR), and point the crashing game to the proper library using:

```
LD_PRELOAD=/usr/lib32/libtcmalloc_minimal.so
```

From this [steam community post](https://steamcommunity.com/app/440/discussions/0/3815166265396512006/).

## Crash with Unity games

Games using Unity, e.g. Papers Please, Vampire Survivors, expect [PulseAudio](../../PulseAudio.md) to be installed and will quietly crash with SIGSEGV on running if it is not installed. You can also use [PipeWire](../../PipeWire.md) with [pipewire-pulse](https://archlinux.org/packages/?name=pipewire-pulse).

## Split lock detection / mitigation

Split lock detection is a warning to aid developers, mitigation on the other hand is designed to hinder performance in order to encourage developers to write better code. This results in significantly reduced performance under a myriad of gaming scenarios[\[1\]](https://www.phoronix.com/news/Linux-Splitlock-Hurts-Gaming), including Counter-Strike Source engine games and games using BattleEye anti-cheat.

Since kernel 6.2, a new sysctl tunable[\[2\]](https://lore.kernel.org/lkml/20221212191524.553244-1-dave.hansen@linux.intel.com/) of `split_lock_mitigate = 1` is available (by default) to enable mitigation, instead of the older[\[3\]](https://www.phoronix.com/news/Linux-5.19-Split-Lock)`split_lock_detect=on` [kernel parameter](../../Kernel_parameters.md).

Upon setting:

```
# echo "kernel.split_lock_mitigate = 0" > /etc/sysctl.d/99-splitlock.conf
```

The kernel will log Steam / Cef lock splitting, but without the sequential access penalty.

> **Note:** Disabling split lock mitigation may have negative impact on overall system performance. It is therefore suggested to use `sysctl` to toggle the flag only when necessary.

Additionally, [GameMode](../../GameMode.md) can be used to toggle this kernel parameter at runtime.
