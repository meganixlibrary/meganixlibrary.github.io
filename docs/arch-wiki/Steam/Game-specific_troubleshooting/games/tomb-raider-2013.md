---
title: "Steam/Game-specific troubleshooting: Games: Tomb Raider (2013)"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Tomb_Raider_(2013)"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Tomb Raider (2013)

## Game immediately closes

Tomb Raider has a very heavy amount of dependency on the Steam runtime, the easiest solution is to just run it using the runtime.

If this does not solve the problem, look up the shared library dependencys of the main executable. Go into your steam directory and do

```
$ ldd steamapps/common/Tomb\ Raider/bin/TombRaider | grep found
```

Note all missing librarys and try installing them from the standard repositories and the AUR. If after that you are still missing librarys you can search on the web for them and download corresponding packaged *.rpm* x86 (32bit) files and extract them into `steamapps/common/Tomb\ Raider/lib/i686/` to provide the missing librarys. Run *ldd* again and see whether you have all the necessary librarys installed. If there are no more missing librarys and the added librarys are of the correct version, architecture and 32/64bit word length and are placed on one of the linkers search paths then the game should work.

Another alternative to this is to do the following in the Launch options:

```
LD_LIBRARY_PATH="$HOME/.local/share/Steam/steamapps/common/Tomb Raider/lib/i686:$LD_LIBRARY_PATH" %command%
```

## Steam Controller not working in-game

If your Steam Controller is correctly recognized and paired but still not working in-game try the following:

- In Steam, non Big Screen, go to *Settings > Account > Beta participation > Change...* and in the dropdown select box select Steam Beta Update
- Restart Steam
- Go to Big Screen and start Tomb Raider

Correctly recognized means you can control the desktop mouse and Steam in Big Picture mode and the controller is shown in the Big Picture settings.

## Failed to Initialize Direct3D

This can happen when switching monitors.

You need to manually edit the preferences file (found in ~/.local/share/feral-interactive/Tomb Raider/) and change the ExclusiveFullscreen option to 0. After this you should be able to successfully start the game (after which you may exit and revert that option to a 1 to restore fullscreen).

## Stuck at the start menu

Tomb Raider for Linux will not start if there are any active VPNs that use TUN devices. This is because it makes incorrect assumptions about the return value of `getifaddrs()`. The only reason it calls `getifaddrs()` is to get the MAC address for a Version 1 UUID, and fall back to a different algorithm if `getifaddrs()` returns no interfaces at all.

One optional solution for such a situation is listed down below, which fixes assumptions made by Tomb Raiders about the output of `getifaddrs()` (see [tomb_raider_vpn_fix/releases](https://github.com/PinkPandaKatie/tomb_raider_vpn_fix/releases) for the original code):

```
#include <stdio.h>
#include <errno.h>
#include <ifaddrs.h>

int getifaddrs(struct ifaddrs **ifap) {
   fprintf(stderr, "\n\n\n---------------- dummied out getifaddrs()!\n\n\n");
   *ifap = NULL;
   return 0;
}

void freeifaddrs(struct ifaddrs *ifap) {
   /* do nothing */
}
```

Compile it using

```
$ gcc -m32 -fPIC -shared file_name.c -o file_name.so -ldl -Wall
```

Then use the following launch option:

```
env LD_PRELOAD=$LD_PRELOAD:path/to/file_name.so %command%
```
