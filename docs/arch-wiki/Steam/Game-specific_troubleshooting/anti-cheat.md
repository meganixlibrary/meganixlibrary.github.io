---
title: "Steam/Game-specific troubleshooting: Anti-cheat"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Anti-cheat"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting.md"
---

# Steam/Game-specific troubleshooting: Anti-cheat

Anti-cheat software is a common component of modern games. There are many anti-cheat implementations, most of which target Windows. Some may work without any further configuration. Consult [are we anti cheat yet](https://areweanticheatyet.com/) for a comprehensive and crowd-sourced list of games using anti-cheats and their compatibility with GNU/Linux or Wine/Proton.

## BattlEye

BattlEye is a cross platform anti-cheat software used by Grand Theft Auto: Online. Native runtime binaries can be installed directly from the Steam store.

> **Note:** BattlEye will degrade system performance unless [#Split lock detection / mitigation](common-steps.md#split-lock-detection--mitigation) is disabled.
