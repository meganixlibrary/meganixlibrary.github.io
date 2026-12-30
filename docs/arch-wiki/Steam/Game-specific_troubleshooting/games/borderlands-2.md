---
title: "Steam/Game-specific troubleshooting: Games: Borderlands 2"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Borderlands_2"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Borderlands 2

> **Warning:** The Linux native version of Borderlands 2 does not have working Steam multiplayer, cannot use Steam Cloud saves made on the Windows version, does not support the *Commander Lilith & the Fight for Sanctuary* DLC, and has several other issues. Most players report via [ProtonDB](https://www.protondb.com/app/49520), that Proton overall works best.

## Proton troubleshooting

### Game crashes instantly on launch

Borderlands 2 is a 32-bit DirectX 9 based game, therefore it is possible on 64-bit installs to be missing 32-bit Vulkan drivers. Installing the [steam-native-runtime](https://archlinux.org/packages/?name=steam-native-runtime) or specifically the appropriate multilib drivers ([lib32-nvidia-utils](https://archlinux.org/packages/?name=lib32-nvidia-utils) or [lib32-vulkan-radeon](https://archlinux.org/packages/?name=lib32-vulkan-radeon) for NVIDIA and AMD Radeon respectively) may resolve the issue.

## Linux Native troubleshooting

### Migrating saves from other platforms

Borderlands 2 does not support cross-platform Steam Cloud syncing, you have to manually copy the files between platforms. Save locations can be found [here](https://pcgamingwiki.com/wiki/Borderlands_2#Game_data). Make sure your user can access the files.

### Using Ctrl Key

Borderlands 2 does not allow the `Ctrl` key to be used by default. The game seems to be accessing keycodes and not keysyms, therefore xmodmap has no affect. A workaround is using *setkeycodes* to map the Ctrl-scancode to some other key, as described in [Map scancodes to keycodes#Using setkeycodes](../../../Map_scancodes_to_keycodes.md#using-setkeycodes). I use `setkeycodes 0x1d 56` (as root) to map Ctrl to Alt before starting the game and `setkeycodes 0x1d 29` to restore the default.

### Logging into SHiFT

Out of the box you will not be able to log into SHiFT since the game expects certificates to be in `/usr/lib/ssl`, which is where Ubuntu stores them. Arch however uses `/etc/ssl`. To resolve the problem, run the game with `SSL_CERT_DIR=/etc/ssl/certs`.

### Game crashes nearly instantly

The game crashes in libopenal directly after launch.

Possible solution 0: Run the game with the `-nostartupmovies` flag. It no longer crashes in libopenal with a general protection error.

Possible solution 1: As of lib32-openal version 1.18.0-1, the game crashes instantly. The possible solutions are to downgrade lib32-openal to 1.17.2-1, or to start the game with `LD_PRELOAD='$HOME/.steam/root/ubuntu12_32/steam-runtime/i386/usr/lib/i386-linux-gnu/libopenal.so.1'`.

In case there are messages like this in the terminal:

```
[  671.617205] Borderlands2[2772]: segfault at 0 ip           (null) sp 00000000ff9a462c error 14 in Borderlands2[8048000+235a000]
```

The following change may help ([source](https://steamcommunity.com/app/49520/discussions/0/348292787746982160/)):

```
LD_PRELOAD='./libcxxrt.so:/usr/$LIB/libstdc++.so.6' %command%
```

Possible solution 2: Launch steam as `steam-native` as described in [#Steam native runtime](../../Troubleshooting.md#steam-native-runtime). If the game still fails to launch even after installing the [steam-native-runtime](https://aur.archlinux.org/packages/steam-native-runtime/) (AUR) meta package, then you might be missing some libraries. You can find those missing libraries as described in [#Debugging shared libraries](../../Troubleshooting.md#debugging-shared-libraries).
