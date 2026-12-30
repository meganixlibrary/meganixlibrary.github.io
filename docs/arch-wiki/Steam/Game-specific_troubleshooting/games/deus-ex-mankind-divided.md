---
title: "Steam/Game-specific troubleshooting: Games: Deus Ex: Mankind Divided"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Deus_Ex:_Mankind_Divided"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Deus Ex: Mankind Divided

> **This article or section is out of date.** **Reason:** The OpenSSL 1.0 package has been dropped, is this game still affected? (Discuss in [Talk:Steam/Game-specific troubleshooting](https://wiki.archlinux.org/title/Talk:Steam/Game-specific_troubleshooting))

Follow [#OpenSSL 1.0 setup](../common-steps.md#openssl-10-setup).

Requires [libidn11](https://aur.archlinux.org/packages/libidn11/) (AUR) & [librtmp0](https://aur.archlinux.org/packages/librtmp0/) (AUR).

Also if you use Bumblebee set your [launch options](../../../Steam.md#launch-options) to:

```
LD_PRELOAD="$LD_PRELOAD:libpthread.so.0:libGL.so.1" __GL_THREADED_OPTIMIZATIONS=1  optirun %command%
```

If the game will not activate and you are running [systemd-resolved](../../../Systemd-resolved.md) and Proton, follow [Steam/Troubleshooting#Games running with Proton 5.13+ have no Internet connectivity](../../Troubleshooting.md#games-running-with-proton-513-have-no-internet-connectivity).
