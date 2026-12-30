---
title: "Steam/Game-specific troubleshooting: Games: Guns of Icarus Online"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Guns_of_Icarus_Online"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Guns of Icarus Online

If you encounter problems, check out the error log:

```
~/.config/unity3d/Muse Games/GunsOfIcarusOnline/Player.log
```

## version \`CURL_OPENSSL_4' not found (required by /usr/lib/libdebuginfod.so.1)

Install the package [lib32-libcurl-compat](https://archlinux.org/packages/?name=lib32-libcurl-compat) and include 'libcurl.so.4' in your LD_PRELOAD in your shell environment like so:

```
export LD_PRELOAD=$LD_PRELOAD libcurl.so.4
```
