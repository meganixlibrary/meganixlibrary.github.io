---
title: "Steam/Game-specific troubleshooting: Games: Dota 2"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Dota_2"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Dota 2

Dependencies:

- [libudev0](https://aur.archlinux.org/packages/libudev0/) (AUR) \[[broken link](https://wiki.archlinux.org/title/Help:Procedures#Fix_broken_package_links): package not found\]
- [libpng12](https://aur.archlinux.org/packages/libpng12/) (AUR)

## In-game font is unreadable

Run the game with `MESA_GL_VERSION_OVERRIDE=2.1`.

## Error with libpangoft2

1. [Install](../../../Help/Reading.md#installation-of-packages) the [pango](https://archlinux.org/packages/?name=pango) package.
2. Remove `libpango-1.0.so` and `libpangoft2-1.0.so` in `GAME/game/bin/linuxsteamrt64`.
3. If you are using Bumblebee add `LD_PRELOAD="libpthread.so.0 libGL.so.1" __GL_THREADED_OPTIMIZATIONS=1 optiru` to your [launch options](../../../Steam.md#launch-options).

## The game does not start

If you run the game from the terminal and, although no error is shown, try disabling: *Steam > Settings > In-Game > Enable Steam Community In-Game*.

Apparently the game [#The Book of Unwritten Tales](the-book-of-unwritten-tales.md) has the same problem. It also describes a workaround that is untested in Dota 2.

## Game runs on the wrong screen

See [GitHub Dota 2 issue #11](https://github.com/ValveSoftware/Dota-2/issues/11)

## Game does not start with libxcb-dri3 error message

After a recent Mesa update, Dota 2 stopped working. The error message is:

```
SDL_GL_LoadLibrary(NULL) failed: Failed loading libGL.so.1: /usr/lib32/libxcb-dri3.so.0: undefined symbol: xcb_send_fd
```

## Game has no audio

This might happen because Dota 2 is trying to output through ALSA, which has already been taken over by PulseAudio. Try installing [pulseaudio-alsa](https://archlinux.org/packages/?name=pulseaudio-alsa) and setting in-game audio output to 'Default'.

## Steam overlay

Steam distributes a copy of libxcb which is incompatible with the latest xorg libxcb. See [\[18\]](https://github.com/ValveSoftware/steam-for-linux/issues/3199), [\[19\]](https://github.com/ValveSoftware/steam-for-linux/issues/3093).

## Clear or disable shader cache for troubleshooting purposes

To clear shader cache delete delete the 570 (Dota's app ID) directory under the steam shadercache directory e.g.

```
/home/username/steam/steamapps/shadercache/
```

To disable shader cache add the following to dota's launch options:

```
-vulkan_disable_steam_shader_cache
```

## Chinese tips and player names not shown

The Chinese characters in tips and player names are displayed as block characters.

The problem is caused by the font packages: [ttf-dejavu](https://archlinux.org/packages/?name=ttf-dejavu), [ttf-liberation](https://archlinux.org/packages/?name=ttf-liberation) and [ttf-ms-fonts](https://aur.archlinux.org/packages/ttf-ms-fonts/) (AUR).

See [GitHub Steam issue #1688](https://github.com/ValveSoftware/Dota-2/issues/1688)

## Chinese input method problem

Dota2 is compatible with [IBus](../../../IBus.md) and [Fcitx](../../../Fcitx.md). XIM support Should be enabled.

```
XMODIFIERS=@im=fcitx %command%
```
