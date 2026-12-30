---
title: "Steam/Game-specific troubleshooting: Games: Counter-Strike: Global Offensive (CS:GO)"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Counter-Strike:_Global_Offensive_(CS:GO)"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Counter-Strike: Global Offensive (CS:GO)

## Game cannot launch and crash with black screen

[CSGO not running on my Arch](https://bbs.archlinux.org/viewtopic.php?pid=2035227#p2035227)

This problem was found after the kernel update to 5.17: the game does not start properly.

A possible workaround is to change `~/.local/share/Steam/steamapps/common/Counter-Strike Global Offensive/csgo/panorama/videos`, rename it to `videos.bak`, then add `-novid` to the startup parameters. The game will lose the background of the main game interface, but can run normally.

## Game starts on the wrong screen

[csgo-osx-linux issue #60](https://github.com/ValveSoftware/csgo-osx-linux/issues/60)

If it happens, go into fullscreen windowed or windowed mode and drag the window to the correct monitor. Then go back into fullscreen, the game should now be on the correct monitor.

## Cannot reach bottom of the screen on menus

[csgo-osx-linux issue #594](https://github.com/ValveSoftware/csgo-osx-linux/issues/594)

If you have a secondary monitor you might have a part of your lower screen you cannot reach in menus. If on GNOME you can try to open the overview (Super key) and drag the game to the other monitor and back.

If you are not on GNOME or dragging the window back and forth did not work you can try to [install](../../../Help/Reading.md#installation-of-packages) [wmctrl](https://archlinux.org/packages/?name=wmctrl) and run this command, where X and Y is the offset of the window and H and W is the size.

```
$ wmctrl -r "Counter-Strike: Global Offensive - OpenGL" -e 0,X,Y,W,H
```

**Example** (Secondary monitor: On the left, 2560x1600. Gaming monitor: On the right, 2560x1440) :

```
$ wmctrl -r "Counter-Strike: Global Offensive - OpenGL" -e 0,2560,0,1600,1200
```

Here X and Y are 2560,0 to move the window to the monitor on the right and W and H are 1600,1200 is set to match the in-game resolution.

## Sound is played slightly delayed

[csgo-osx-linux issue #45](https://github.com/ValveSoftware/csgo-osx-linux/issues/45)

See [PulseAudio/Troubleshooting#Laggy sound](../../../PulseAudio/Troubleshooting.md#laggy-sound) for a possible solution.

## Mouse not working in-game

If your mouse works in the main menu but not in-game, run the game with `SDL_VIDEO_X11_DGAMOUSE=0`. [\[13\]](https://bbs.archlinux.org/viewtopic.php?id=184905) If it still does not work, turn off "Raw Input" in the in-game settings.

## Brightness slider not working

[Install](../../../Help/Reading.md#installation-of-packages) [xorg-xrandr](https://archlinux.org/packages/?name=xorg-xrandr) and run `xrandr` to find out the name of your connected display output.

Edit `GAME/csgo.sh` and add the following lines (adapt *output_name*):

```
# gamma correction
xrandr --output output_name --gamma 1.6:1.6:1.6 # play with values if required
STATUS=42
while [$STATUS -eq 42]; do
 ...
done
# restore gamma
xrandr --output output_name --gamma 1:1:1
exit $STATUS
```

## Microphone not working

[csgo-osx-linux issue #573](https://github.com/ValveSoftware/csgo-osx-linux/issues/573#issuecomment-174016722)

CS:GO uses the default PulseAudio sound device ignoring what is configured in Steam settings.

First find out the source name of your microphone (it should start with `alsa_input.`):

```
$ pacmd list-sources
```

Then set the default device (change the name accordingly):

```
$ pacmd set-default-source device_name
```

Also lower the microphone level to 60% otherwise you will get some nasty background noise and you will be difficult to understand (change the name accordingly):

```
$ pacmd set-source-volume device_name 0x6000
```

## Mouse is unrensponsive or moves slowly

Set launch options to:

```
vblank_mode=0 %command%
```

Works with almost any other game.

## Game crashes on startup with game controller plugged in

- The solution is to add `-nojoy` to the launch options: [csgo-osx-linux issue #1757](https://github.com/ValveSoftware/csgo-osx-linux/issues/1757)

- Another solution: delete startup video: [csgo-osx-linux issue #2659](https://github.com/ValveSoftware/csgo-osx-linux/issues/2659#issuecomment-934357559)

## Some texts are missing or mis-positioned

[Generate](../../../Locale.md#generating-locales) the `en_US.UTF-8` locale will solve the problem.

## Stuck on map loading "Initializing World"/"Loading Resources" with AMD Radeon RX 6000 series

[csgo-osx-linux issue #2801](https://github.com/ValveSoftware/csgo-osx-linux/issues/2801)

When using the amdgpu driver, some users [\[14\]](https://community.amd.com/t5/graphics/amd-csgo-loading-bug-on-current-graphics-hardware-drivers/m-p/474323) experience a problem with map loading taking longer than one minute and being stuck on "Initializing World" or "Loading Resources". You can try the following workaround:

Create the file:

`/etc/udev/rules.d/70-amdgpu-mclk.rules`
```
KERNEL=="card0", SUBSYSTEM=="drm", DRIVERS=="amdgpu", ATTR{device/power_dpm_force_performance_level}="manual", ATTR{device/pp_dpm_mclk}="1 2 3"
```

This disables the lowest memory clock state "0".

Activate immediately by [reloading udev rules](../../../Udev.md#loading-new-rules).
