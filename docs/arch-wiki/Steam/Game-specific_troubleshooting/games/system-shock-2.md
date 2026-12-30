---
title: "Steam/Game-specific troubleshooting: Games: System Shock 2"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#System_Shock_2"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: System Shock 2

You get these errors when running it with the native client:

```
C:\windows\system32\winedevice.exe: symbol lookup error: /usr/lib32/libX11.so.6: undefined symbol: xcb_wait_for_reply64
C:\windows\system32\wineboot.exe: symbol lookup error: /usr/lib32/libX11.so.6: undefined symbol: xcb_wait_for_reply64
```

Just delete or rename the libxcb library it got shipped with:

```
mv /mnt/olhdd/steam/steamapps/common/SS2/lib/libxcb.so.1{,.old}
mv /mnt/olhdd/steam/steamapps/common/SS2/lib/libxcb.so.1.1.0{,.old}
```

## Game does not launch

If you encounter the game not launching, do the following:

1. Move `libsteam_api.so` from the `SS2/Bin` directory within the main Steam common directory and transfer it to the `SS2` main game directory, not the `SS2/Bin` subdirectory.
2. Put `LD_PRELOAD='/usr/$LIB/libxcb.so.1' %command%` into the [launch options](../../../Steam.md#launch-options).

Once all of these have been implemented, the game should work.

## Resolution fix

You may encounter some resolution problems with this game on Steam not working properly in full screen mode. Do the following:

1. Open `cam.cfg` in the `SS2` directory, you may have to search for it via the search mode while in the game directory.
2. Place `game_screen_size 1024 768` or `game_screen_size 1920 1080` depending on your resolution and put `game_full_screen 1` into bottom of the `cam.cfg` file.
3. Go to `cam_ext.cfg` and next to the display setting place a semicolon prefix next to the `use_d3d_display` option so it should be like this: `;use_d3d_display`

It should then properly not go off-screen and should stay full screen within the active main screen.
