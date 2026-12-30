---
title: "Steam/Game-specific troubleshooting: Games: Hyper Light Drifter"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Hyper_Light_Drifter"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Hyper Light Drifter

## The controller does not work

[Install](../../../Help/Reading.md#installation-of-packages) [lib32-sdl2](https://aur.archlinux.org/packages/lib32-sdl2/) (AUR) and run the game with `LD_PRELOAD=libSDL2.so`.

See the following Steam Community discussions:

- [Controller Issues](https://steamcommunity.com/app/257850/discussions/1/365163686036494421)
- [Common Bugs + Known Issues](https://steamcommunity.com/app/257850/discussions/1/365163686045397160/)

It is suggested to run the *next_update* branch to get new fixes, there however currently is a libcurl segfault keeping it from starting without special workarounds.

## Missing libcurl.so.4 or version CURL_OPENSSL_3 not found

Refer to [#Missing libcurl.so.4 or version CURL_OPENSSL_3 not found](../common-steps.md#missing-libcurlso4-or-version-curl_openssl_3-not-found).
