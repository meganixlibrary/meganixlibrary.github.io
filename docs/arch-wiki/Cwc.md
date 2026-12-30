---
title: "Cwc"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Cwc"
license: "GFDL-1.3-or-later"
categories: ["Dynamic window managers", "Tiling window managers"]
revision: 871053
updated: "2026-04-12"
---

# Cwc

**Related articles**

- [Comparison of tiling window managers](Comparison_of_tiling_window_managers.md)
- [Desktop environment](Desktop_environment.md)
- [Display manager](Display_manager.md)
- [Window manager](Window_manager.md)

[CwC](https://github.com/Cudiph/cwcwm?tab=readme-ov-file#about-cwc) is:

an extensible [Wayland](Wayland.md) compositor with dynamic window management based on [wlroots](https://gitlab.freedesktop.org/wlroots). Highly influenced by [Awesome](Awesome.md) window manager, CwC uses [Lua](https://en.wikipedia.org/wiki/Lua) for its configuration and [C](https://en.wikipedia.org/wiki/C_%28programming_language%29) plugins for extensions.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [cwc](https://aur.archlinux.org/packages/cwc/) (AUR) package.

## Starting

Select *cwc* from the menu in a [display manager](Display_manager.md) of choice.

### LXQT

[LXQt#Wayland Session](LXQt.md#wayland-session)

## Configuration

System-wide CwC configuration files are in `/usr/share/cwc/defconfig/` while user configuration files are in `~/.config/cwc`:

- `rc.lua` — the main CwC resource configuration file.
- `keybindings.lua` — CwC keybindings
- `oneshot.lua` — where to launch startup apps

### Creating the configuration file

First, run the following to create the directory needed in the next step:

```
$ mkdir -p ~/.config/cwc/
```

Whenever started, CwC will attempt to use whatever custom settings are contained in `~/.config/cwc/rc.lua`. Then fall back to `/usr/share/cwc/defconfig/` This file is not created by default, so we must copy the template file first:

```
$ cp /usr/share/cwc/defconfig/* ~/.config/cwc/
```

### Autostart

Autostarting is done by

```
~/.config/cwc/oneshot.lua
```

for example:

```
cwc.spawn_with_shell("swaybg --output '*' --color '#222222'")
```

#### Wallpaper

You can use a wallpaper setter such as [feh](Feh.md) or [awww](https://archlinux.org/packages/?name=awww).

## Tips and tricks

### Screenshot

See [Keyboard input](Keyboard_input.md) to ensure the `PrtSc` button is assigned correctly. Then install a [screen capturing program](Screen_capture.md) such as [flameshot](Flameshot.md)

Add to the `globalkeys` array:

```
kbd.bind({ MODKEY }, "Print", function()
   cwc.spawn_with_shell("flameshot full")
```

### Removing window gaps

it is possible to remove the small gaps between windows; in the *screen/tag config* table there is a *properties* section, add to it:

```
cwc.screen.set_useless_gaps(3)
```

### Media controls

It is possible to control both volume and media playback via a combination of [amixer(1)](https://man.archlinux.org/man/amixer.1) (available via the [alsa-utils](https://archlinux.org/packages/?name=alsa-utils) package) and [playerctl](https://archlinux.org/packages/?name=playerctl). The following can be added to the relevant key binding section of your rc.lua configuration file:

```
  ------------ Audio Media Keys
   kbd.bind({}, "XF86AudioLowerVolume", function()
       local cmd = string.format("pactl set-sink-volume @DEFAULT_SINK@ %s%%", "-3")
       cwc.spawn_with_shell(cmd)
   end, { exclusive = true, repeated = true })
   kbd.bind({}, "XF86AudioRaiseVolume", function()
       local cmd = string.format("pactl set-sink-volume @DEFAULT_SINK@ %s%%", "+3")
       cwc.spawn_with_shell(cmd)
   end, { exclusive = true, repeated = true })
   kbd.bind({}, "XF86AudioMute", function()
       cwc.spawn_with_shell("pactl set-sink-mute @DEFAULT_SINK@ toggle")
   end, { exclusive = true })
   kbd.bind({}, "XF86AudioMicMute", function()
       cwc.spawn_with_shell("pactl set-source-mute @DEFAULT_SOURCE@ toggle")
   end, { exclusive = true })
```

```
   -------------- Media Player Keys
   kbd.bind({}, "XF86AudioPlay", function()
       cwc.spawn_with_shell("playerctl play-pause")
   end, { exclusive = true })
   kbd.bind({}, "XF86AudioNext", function()
       cwc.spawn_with_shell("playerctl next")
   end, { exclusive = true })
   kbd.bind({}, "XF86AudioPrev", function()
       cwc.spawn_with_shell("playerctl previous")
   end, { exclusive = true })
   kbd.bind({}, "XF86AudioStop", function()
       cwc.spawn_with_shell("playerctl stop")
   end, { exclusive = true })
   kbd.bind({}, "XF86AudioRewind", function()
       cwc.spawn_with_shell("playerctl position 5-")
   end, { exclusive = true })
   kbd.bind({}, "XF86AudioForward", function()
       cwc.spawn_with_shell("playerctl position 5+")
   end, { exclusive = true })
```

### Waybar

To use cwc with waybar you will need to load the plugin:

`~/.config/cwc/oneshot.lua`
```
cwc.plugin.load(plugins_folder .. "/dwl-ipc.so")
```

Then follow the [dwl](https://github.com/Alexays/Waybar/wiki/Module:-Dwl) waybar page

## Troubleshooting

### Java GUI appears gray

See [Java#Gray window, applications not resizing with WM, menus immediately closing](Java.md#gray-window-applications-not-resizing-with-wm-menus-immediately-closing) and [\[1\]](https://bbs.archlinux.org/viewtopic.php?pid=450870).

## See also

- <https://cudiph.github.io/cwc/apidoc/> — API documentation
- <https://www.lua.org/pil/> — Programming in Lua (first edition)
