---
title: "Sway"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Sway"
license: "GFDL-1.3-or-later"
categories: ["Wayland compositors"]
revision: 885570
updated: "2026-09-12"
---

# Sway

**Related articles**

- [Window manager](Window_manager.md)

Sway (contracted from **S**irCmpwn's **Way**land compositor [\[1\]](https://github.com/swaywm/sway/blob/f0ddf6d74c98ba6c502783b8f41be859c56712c9/README.md)) is a compositor for [Wayland](Wayland.md) designed to be fully compatible with [i3](I3.md). According to [the official website](https://swaywm.org):

Sway is a tiling Wayland compositor and a drop-in replacement for the i3 window manager for X11. It works with your existing i3 configuration and supports most of i3's features, plus a few extras.

If you are interested in eye-candy, [swayfx](https://aur.archlinux.org/packages/swayfx/) (AUR) exists as a fork of sway with popular eye-candy effects.

[sway-scroll-git](https://aur.archlinux.org/packages/sway-scroll-git/) (AUR) is another fork of sway with a scrolling layout like PaperWM or [niri](Niri.md). It also supports animations, window content scaling and several overview modes.

## Installation

Sway can be [installed](Help/Reading.md#installation-of-packages) with the [sway](https://archlinux.org/packages/?name=sway) package. Always update *wlroots* when you update *sway*, due to tight dependencies.

> **Note:** All proprietary graphics drivers are [not supported](https://github.com/swaywm/sway/wiki#nvidia-users), including [NVIDIA](NVIDIA.md). After NVIDIA driver version 495, sway works if you enable [kernel mode setting](NVIDIA.md#drm-kernel-mode-setting) and run sway with `--unsupported-gpu`.

You may also install [swaylock](https://archlinux.org/packages/?name=swaylock), [swayidle](https://archlinux.org/packages/?name=swayidle), and [swaybg](https://archlinux.org/packages/?name=swaybg) to lock your screen, set up an idle manager, and set wallpapers, respectively.

The default application launcher is [wmenu](https://archlinux.org/packages/?name=wmenu) and the default [terminal emulator](List_of_applications/Utilities/terminal.md#terminal-emulators) is [foot](Foot.md). Before starting *sway* it is advisable to either install them or set a new launcher and terminal in the configuration. For other Wayland-compatible versions of some useful i3 packages you can look at the [migration guide](https://github.com/swaywm/sway/wiki/i3-Migration-Guide) on the Sway wiki.

## Starting

Before Sway can be started, it needs access to your hardware devices such as your keyboard, mouse, and graphics card. The collection of these hardware devices is called a seat, as mentioned in [sd-login(3) § DEFINITION OF TERMS](https://man.archlinux.org/man/sd-login.3#DEFINITION_OF_TERMS)。

On Arch Linux, Sway can get access to your seat using either

- [systemd-logind(8)](https://man.archlinux.org/man/systemd-logind.8) and [polkit](https://archlinux.org/packages/?name=polkit), or
- [seatd](https://archlinux.org/packages/?name=seatd), which will be installed alongside Sway as a dependency of [wlroots0.20](https://archlinux.org/packages/?name=wlroots0.20)

If `polkit` is already installed on your system, Sway should automatically get access to your seat.

Alternatively, if `polkit` is not installed on your system and you want to use `seatd` instead, add yourself to the `seat` [user group](Users_and_groups.md#group-management) and [enable/start](Help/Reading.md#control-of-systemd-units) `seatd.service`, then re-log.

You can pick one of the following methods to start Sway.

### Manually

To start Sway, simply type `sway` in the Linux console.

### Automatically on TTY login

Similarly to X, Sway can be started by adding the following to your shell initialization file (see [Command-line shell#Login shell](Command-line_shell.md#login-shell)):

```
if [ -z "$WAYLAND_DISPLAY" ] && [ -n "$XDG_VTNR" ] && [ "$XDG_VTNR" -eq 1 ] ; then
    exec sway
fi
```

For more details, see [Xinit#Autostart X at login](Xinit.md#autostart-x-at-login)

### From a display manager

The sway session is located at `/usr/share/wayland-sessions/sway.desktop`. It is automatically recognized by modern display managers like [GDM](GDM.md) and [SDDM](SDDM.md).

It is also possible to start sway as a [systemd user service](https://github.com/swaywm/sway/wiki/Systemd-integration#running-sway-itself-as-a---user-service) through the display manager.

Also you can use text-based session manager, see [Display manager#Console](Display_manager.md#console).

## Configuration

If you already use i3, you may copy your i3 configuration to `~/.config/sway/config` and it should work out of the box. Otherwise, copy the sample configuration file located at `/etc/sway/config` to `~/.config/sway/config`. See [sway(5)](https://man.archlinux.org/man/sway.5) for information on the configuration.

> **Note:** The user configuration is expected to contain `include /etc/sway/config.d/*` in order to apply configuration snippets from drop-in files. The [sway](https://archlinux.org/packages/?name=sway) package provides the `50-systemd-user.conf` drop-in file, which imports several environment variables into the systemd user session and dbus. This is required for several applications such as [xdg-desktop-portal-wlr](https://archlinux.org/packages/?name=xdg-desktop-portal-wlr).

### Keymap

By default, sway starts with the US QWERTY keymap. To configure per-input:

`~/.config/sway/config`
```
input * {
    xkb_layout "us,de,ru"
    xkb_variant "colemak,,typewriter"
    xkb_options "grp:win_space_toggle,caps:none"
}

input <identifier> xkb_model "pc101"
```

More details are available in [xkeyboard-config(7)](https://man.archlinux.org/man/xkeyboard-config.7) and [sway-input(5)](https://man.archlinux.org/man/sway-input.5).

The keymap can also be configured using environment variables (`XKB_DEFAULT_LAYOUT`, `XKB_DEFAULT_VARIANT`, etc.) when starting `sway`. The configuration options take precedence over environment variables.

### Typematic delay and rate

To change typematic delay and rate, you can add the following lines to your `input` section:

`~/.config/sway/config`
```
input <identifier> repeat_delay 300
input <identifier> repeat_rate 30
```

### Statusbar

Sway ships with a default status bar in the form of *swaybar* which runs in a pure [Wayland](Wayland.md) environment. *swaybar* can call a shell script or other program to show information in the status bar. See [sway-bar(5)](https://man.archlinux.org/man/sway-bar.5) and [swaybar-protocol(7)](https://man.archlinux.org/man/swaybar-protocol.7) for details.

> **Tip:** *swaybar* does not fully support [tray icons](https://github.com/swaywm/sway/issues/3799). Consider an alternative like [waybar](Waybar.md) which can be enabled by setting `swaybar_command waybar` in the `bar` section.

Installing [i3status](I3.md#i3status) is an option to obtain a practical, default status bar under Wayland. All you have to do is add the following snippet at the end of your sway config:

`~/.config/sway/config`
```
bar {
    status_command i3status
}
```

If you want to enable colored output for i3status, you need to adjust the following part in the i3status configuration:

`~/.config/i3status/config`
```
general {
    colors = true
    interval = 5
}
```

### Outputs

The `output` command in `sway` allows for the detailed configuration of different display outputs. This includes settings for wallpaper, scale factor, position, and more. You can combine multiple output commands into one line, as needed.

`~/.config/sway/config`
```
output HDMI-A-1 mode 1920x1080 pos 1920 0 bg ~/wallpaper.png stretch
```

Outputs can be specifically addressed by employing their designated output names, by universally matching all outputs with `"*"`, or through utilizing the distinct names of the displays (a string consisting of the make, model and serial). For example:

`~/.config/sway/config`
```
output "Some Company ABC123 0x00000000" pos 1920 0
```

You can get a list of output names and additional information using the command:

```
$ swaymsg -t get_outputs
```

For a deeper dive into configurations and additional options, consult [sway-output(5)](https://man.archlinux.org/man/sway-output.5).

#### Wallpaper

The displaying of a wallpaper in sway is handled by a dedicated program. The simplest example is [swaybg](https://archlinux.org/packages/?name=swaybg), which `sway` can manage directly. [swaybg](https://archlinux.org/packages/?name=swaybg) must be installed if needed in order to run the `output ... bg` command.

The following line, which can be included anywhere in sway's configuration file, sets a background image on all displays:

`~/.config/sway/config`
```
output "*" bg /path/to/image fill
```

Of course `/path/to/image` should be replaced with the path to an existing image file.

Solid colors may be set as follows:

```
output * bg #000000 solid_color
```

See the [Sway wiki](https://github.com/swaywm/sway/wiki/Useful-add-ons-for-sway#wallpaper) for additional tools and utilities for wallpaper management.

#### HiDPI

> **Note:** Xwayland will also be scaled and lose all resolution bigger then scaled [\[2\]](https://github.com/swaywm/sway/issues/5444). If you want to run a program under Xwayland with native resolution, you need to disable scaling. You can do this temporarily while using the program, for example with swaymsg: `swaymsg output "*" scale 1`. To revert back to automatic set to `0`.

##### Automatic

Sway automatically applies integer scaling by default. If the following conditions hold: [\[3\]](https://github.com/swaywm/sway/blob/1.9/sway/config/output.c#L317-L368)

- The screen provides valid physical dimension information via EDID.
- Both dimensions have a ratio of `(resolution dimension in pixels) / (physical dimension in inches)` (DPI) of at least 192.
- The screen resolution has a height of at least 1200px.

then Sway will use 2x scaling. Some devices, such as the [Framework Laptop 16](Framework_Laptop_16.md), have a DPI that is close to (but not quite) 192. In these cases, you may want to manually configure fractional scaling.

##### Manual

Set your displays scale factor with the `output` command in your configuration file. The scale factor can be fractional, but it is usually 2 for HiDPI screens.

`~/.config/sway/config`
```
output <name> scale <factor>
```

You can find your display name with the following command:

```
$ swaymsg -t get_outputs
```

#### Tearing

By default, sway will synchronize frame updates (vsync) to make frame-perfect output without tearing, at the cost of latency. But in some cases it is useful to disable vsync to make output more smooth (e.g. video games):

`~/.config/sway/config`
```
output <name> allow_tearing yes
output * max_render_time off
```

### Input devices

It is possible to tweak specific input device configurations. For example, to enable tap-to-click and natural scrolling for all touchpads:

`~/.config/sway/config`
```
input type:touchpad {
    tap enabled
    natural_scroll enabled
}
```

To set the configuration for a particular touchpad, use `swaymsg -t get_inputs` to obtain a device identifier and use it instead of `type:touchpad`.

> **Note:** The output from the `swaymsg -t get_inputs` command may contain "\\" to escape symbols like "/" (e.g. `"2:14:ETPS\/2_Elantech_Touchpad"`). These need to be removed.

More documentation and options like acceleration profiles or disabling input entirely can be found in [sway-input(5)](https://man.archlinux.org/man/sway-input.5).

If you use a graphics tablet, see [Graphics tablet#Sway](Graphics_tablet.md#sway).

#### Touch display mapping

Touch input targets for touch displays used in a multi-display environment can be mapped to only that touch display.

`~/.config/sway/config`
```
set $display1       "Dell Inc. DELL P2414H VHVTW542165L"
set $display2       "Dell Inc. DELL P2418HT MYDM775F152L"
set $display2-touch "8146:24835:Melfas_LGD_AIT_Touch_Controller"

input $display2-touch map_to_output $display2
```

### Custom keybindings

[Special keys](Keyboard_input.md) on your keyboard can be used to execute commands, for example to control volume, monitor brightness or media players:

`~/.config/sway/config`
```
# Special keys to adjust volume via PulseAudio
bindsym --locked XF86AudioRaiseVolume exec pactl set-sink-volume @DEFAULT_SINK@ +5%
bindsym --locked XF86AudioLowerVolume exec pactl set-sink-volume @DEFAULT_SINK@ -5%
bindsym --locked XF86AudioMute exec pactl set-sink-mute @DEFAULT_SINK@ toggle
bindsym --locked XF86AudioMicMute exec pactl set-source-mute @DEFAULT_SOURCE@ toggle

# Special keys to control media via playerctl                                              
bindsym --locked XF86AudioPlay exec playerctl play-pause
bindsym --locked XF86AudioPause exec playerctl play-pause
bindsym --locked XF86AudioPrev exec playerctl previous
bindsym --locked XF86AudioNext exec playerctl next
bindsym --locked XF86AudioStop exec playerctl stop

# Special keys to adjust brightness via brightnessctl                                      
bindsym --locked XF86MonBrightnessDown exec brightnessctl set 5%-
bindsym --locked XF86MonBrightnessUp exec brightnessctl set 5%+

# Special key to take a screenshot with grim                                               
bindsym Print exec grim

# Special key to start an application with wmenu-run                                       
bindsym XF86Search exec wmenu-run
```

> **Note:** The `--locked` at bindsym allows a keybinding to be executed while the lockscreen is active.

For details and alternative utilities, see:

- [PulseAudio#Keyboard volume control](PulseAudio/tips-and-tricks.md#keyboard-volume-control),
- [WirePlumber#Keyboard volume control](WirePlumber.md#keyboard-volume-control),
- [ALSA#Keyboard volume control](Advanced_Linux_Sound_Architecture.md#keyboard-volume-control),
- [Backlight#Backlight utilities](Backlight.md#backlight-utilities),
- [MPRIS](MPRIS.md).

> **Tip:** [wev](https://archlinux.org/packages/?name=wev) is a tool which provides functionality similar to that of [xorg-xev](https://archlinux.org/packages/?name=xorg-xev), but on Wayland.

> **Note:** Systemd handles some special keys like the power key and lid open as well as close events. These may interfere with the ones configured in sway. See [loginctl(1)](https://man.archlinux.org/man/loginctl.1) and [logind.conf(5)](https://man.archlinux.org/man/logind.conf.5) for details on how to configure them in [systemd](Systemd.md).

#### Graphical indicator bars

It is often desirable to have the current level of some percentage-valued setting, such as brightness or volume, be indicated by a graphical bar when it is adjusted. A good option for providing this facility in Sway is [wob](https://archlinux.org/packages/?name=wob) (alternatively [wob-git](https://aur.archlinux.org/packages/wob-git/) (AUR)), which provides a subset of the functionality of the popular X tool [xob](https://aur.archlinux.org/packages/xob/) (AUR) but as a native Wayland utility implementing the layer-shell protocol. See the [project website](https://github.com/francma/wob) for usage examples.

#### Overview of workspaces

If you are using a lot of workspaces with a lot of windows and cannot follow what is where any more, then [sov](https://aur.archlinux.org/packages/sov/) (AUR) can come in handy. It is an overlay that shows schemas for all workspaces to make navigation in sway easier. It shows program names, window titles, supports multi-output setup. See the [project page](https://github.com/milgra/sov) for more information.

### Idle

Sway has a dedicated idle management daemon named [swayidle](https://archlinux.org/packages/?name=swayidle) to handle idling sessions. There are different ways to start and parameterize the daemon. The simplest is to use the configuration of sway itself. `swayidle` accepts a multitude of arguments to configure events like `timeout` (a.k.a. idling), `resume` (not idle anymore, after a timeout), `before-sleep` etc. See [swayidle(1)](https://man.archlinux.org/man/swayidle.1) for more details and further explanations of the events. Each event can then be assigned an action. To assign multiple actions to an event simply repeat the trigger.

The following instructs `swayidle` to lock the screen after 30 minutes and turn it off five seconds after:

`~/.config/sway/config`
```
exec swayidle -w \
	timeout 1800 'swaylock -f' \
	timeout 1805 'swaymsg "output * power off"' \
		resume 'swaymsg "output * power on"'
```

To turn off a locked screen much sooner e.g. after 10 seconds, grep the process list for your locking manager and execute `swaymsg "output * power off"` accordingly like so:

```
timeout 10 'if pgrep -x swaylock; then swaymsg "output * power off"; fi' resume 'if pgrep -x swaylock; then swaymsg "output * power on"; fi'
```

In order to lock the screen before suspending and pause any playing media, append the following instruction to the swayidle command:

```
before-sleep 'playerctl pause; swaylock -f'
```

> **Note:** Systemd too handles some idle events which may conflict with the ones configured in sway. See [loginctl(1)](https://man.archlinux.org/man/loginctl.1) and [logind.conf(5)](https://man.archlinux.org/man/logind.conf.5) for details on how to configure them.

If you do not want swaylock to trigger while videos are playing in Firefox, Chrome or VLC, you can use [idlehack-git](https://aur.archlinux.org/packages/idlehack-git/) (AUR) to listen for dbus screensaver inhibit requests and invoke swayidle-inhibit. Programs like Firefox, Chrome and VLC emit these events to prevent the system from going idle.

#### Screen content shown briefly upon resume

Using `before-sleep swaylock`, might cause screen content to be briefly shown upon resume. To mitigate this, you can let logind to ignore lid events and use sway to handle lid and power button events.

`/etc/systemd/logind.conf`
```
[Login]
HandlePowerKey=ignore
HandlePowerKeyLongPress=ignore
HandleSuspendKey=ignore
HandleLidSwitch=ignore
HandleLidSwitchExternalPower=ignore
HandleLidSwitchDocked=ignore
```

`~/.config/sway/config`
```
bindswitch --locked lid:toggle exec swaylock --daemonize && systemctl sleep

exec swayidle -w \
          timeout 60  'if pgrep swaylock; then systemctl sleep; fi' \
          timeout 150 'swaylock --daemonize' \
          timeout 155 'systemctl sleep'
```

We use `--locked` option for suspending the system when the lid is toggled during lock screen. If you are using clamshell mode, you can unset the lid binding with `unbindswitch lid:toggle`. `pgrep swaylock` is for suspending the computer again during accidental wake-ups.

logind integration is considered [buggy](https://github.com/swaywm/swayidle/pull/133) and is [hard to maintain](https://github.com/swaywm/swayidle/issues/117). See also [\[4\]](https://whynothugo.nl/journal/2022/10/26/systemd-locking-and-sleeping/).

### Floating windows

To enable floating windows or window assignments, open the application and then use the `app_id`, the `class`, the `instance` and the `title` attributes to enable floating windows/window assignments. The following command will list the properties of all the open windows.

```
$ swaymsg -t get_tree
```

To get only the `app_id`'s of all open windows use:

```
$ swaymsg -t get_tree | grep "app_id"
```

To get the `app_id` of the focused window use:

```
$ swaymsg -t get_tree | jq -r '..|try select(.focused == true)'
```

X11 windows do not have an `app_id` property. However, you can use attributes like `class`, `window_type`, `window_role` and/or the `instance` to match them. You can search the output of `swaymsg -t get_tree` and create fine grained rules for your windows.

`~/.config/sway/config`
```
for_window [app_id="galculator"] floating enable
for_window [window_type="dialog"] floating enable
for_window [window_role="dialog"] floating enable
assign [app_id="firefox"] 3
assign [class="^Urxvt$" instance="^htop$"] 9
```

This is similar to using [xorg-xprop](https://archlinux.org/packages/?name=xorg-xprop) to find the `class` or `wm_name` attributes in [X11](Xorg.md).

When using multiple monitors, the floating scratchpad window can get too large, covering more than one monitor. This command centers and resizes the floating window to 80% of the current monitor's size:

```
$ swaymsg move position center; swaymsg resize set 80ppt 80ppt
```

### Clipboard

See [Clipboard](Clipboard.md).

### Xresources

Copy `~/.Xresources` to `~/.Xdefaults` to use them in Sway.

### Xwayland

See [Wayland#Xwayland](Wayland.md#xwayland) for details and an overview of available packages.

The use of Xwayland is enabled by default.

If you would like to disable Xwayland entirely and run a "pure" Wayland session, set the following to deactivate the use of Xwayland:

`~/.config/sway/config`
```
xwayland disable
```

If you would like to be able to tell at a glance which windows are using Xwayland, set the following:

`~/.config/sway/config`
```
for_window [shell="xwayland"] title_format "[XWayland] %title"
```

> **Note:** Some programs need [special environment variables or configuration options](Wayland.md#gui-libraries) to run natively under Wayland, and other programs (including most proprietary applications) do not support Wayland at all. Currently it is recommended to keep Xwayland on so that legacy applications can be used.

### Use another wlroots renderer

To use another renderer such as Vulkan, see [Wayland#Use another renderer for wlroots based compositor](Wayland.md#use-another-renderer-for-wlroots-based-compositor).

### Autostart

See [i3#Autostart](I3.md#autostart), adjusting the configuration file name for sway.

## Tips and tricks

### Activating numlock on startup

By default, sway initially disables the `NumLock` key on startup. To enable it on startup, set the `xkb_numlock` input configurations to `enable` for your keyboards. For example, to do so on all keyboards, add the following line to your sway configuration:

`~/.config/sway/config`
```
input type:keyboard xkb_numlock enabled
```

In either case, the `NumLock` keys may be toggled by pressing the relevant keys on a keyboard.

> **Tip:** The same can be done for `CapsLock` with `xkb_capslock` if desired.

> **Note:** Enabling these using the wildcard identifier may cause Firefox to crash upon reloading your sway configuration file: [Bugzilla 1652820](https://bugzilla.mozilla.org/show_bug.cgi?id=1652820). Try [specifying the keyboard](https://bugzilla.mozilla.org/show_bug.cgi?id=1652820#c31) instead.

### Current keyboard layout

The current keyboard layout can be retrieved (using [jq](https://archlinux.org/packages/?name=jq)) as follows, where `kbd_identifier` needs to be replaced with your keyboard's identifier:

```
$ swaymsg -t get_inputs | jq -r '.[] | select(.identifier == "kbd_identifier") | .xkb_active_layout_name'
```

### Compose key

To set up `PrintScreen` as the [compose key](Xorg/Keyboard_configuration.md#configuring-compose-key):

```
$ swaymsg 'input * xkb_options compose:prsc'
```

The available key combinations can be looked up as shown in [Xorg/Keyboard configuration#Configuring compose key](Xorg/Keyboard_configuration.md#configuring-compose-key). The combinations for the compose key can also be configured in the [XCompose file](Xorg/Keyboard_configuration.md#key-combinations). Applications need to be restarted for this change to take effect.

### Backlight toggle

To turn off (and on) your displays with a key (e.g. `Pause`) bind the following script in your Sway `config`:

```
#!/bin/sh
read lcd < /tmp/lcd
    if [ "$lcd" -eq "0" ]; then
        swaymsg "output * power on"
        echo 1 > /tmp/lcd
    else
        swaymsg "output * power off"
        echo 0 > /tmp/lcd
    fi
```

Or you can use the [toggle](https://github.com/swaywm/sway/pull/6099) option directly, but you need to specify an output explicitly if you have multiple monitors:

```
$ swaymsg "output output_name power toggle"
```

### Screen capture and screen sharing

See [Screen capture#Wayland](Screen_capture.md#wayland).

### Color temperature adjustment

See [Backlight#Wayland](Backlight.md#wayland).

### Color profile

It is possible to use a color profile by adding the following line to your config file:

`~/.config/sway/config`
```
output * color_profile icc /path/to/your/color_profile.icc
```

### Control swaynag with the keyboard

Swaynag, the default warning/prompt program shipped with sway, only supports user interaction with the mouse. A helper program such as [swaynagmode](https://aur.archlinux.org/packages/swaynagmode/) (AUR) may be used to enable interaction via keyboard shortcuts.

Swaynagmode works by first launching swaynag, then listening for signals which trigger actions such as selecting the next button, dismissing the prompt, or accepting the selected button. These signals are sent by launching another instance of the swaynagmode script itself with a control argument, such as `swaynagmode --select right` or `swaynagmode --confirm`.

Swaynagmode by default triggers the sway mode `nag` upon initialization, followed by `default` on exit. This makes it easy to define keybindings in your sway configuration:

`~/.config/sway/config`
```
set $nag exec swaynagmode
mode "nag" {
  bindsym {
    Ctrl+d    mode "default"

    Ctrl+c    $nag --exit
    q         $nag --exit
    Escape    $nag --exit

    Return    $nag --confirm

    Tab       $nag --select prev
    Shift+Tab $nag --select next

    Left      $nag --select next
    Right     $nag --select prev

    Up        $nag --select next
    Down      $nag --select prev
  }
}
```

Note that, beginning in sway version 1.2, mode names are case-sensitive.

You can configure sway to use swaynagmode with the configuration command `swaynag_command swaynagmode`.

### Change cursor theme and size

To set the [cursor theme](Cursor_themes.md) and size:

`~/.config/sway/config`
```
seat seat0 xcursor_theme my_cursor_theme my_cursor_size
```

Where `my_cursor_theme` can be set to or replaced by a specific value like `default`, `Adwaita` or `Simple-and-Soft`, and `my_cursor_size` a value like `48`.

You can inspect their values with `echo $XCURSOR_SIZE` and `echo $XCURSOR_THEME`.

Note that you need to reload the application to see the changes.

> **Note:** Wayland uses client-side cursors. It is possible that applications do not evaluate the values of `$XCURSOR_SIZE` and `$XCURSOR_THEME`.

### Manage Sway-specific daemons with systemd

Systemd provides the [user units](Systemd/User.md) `graphical-session.target` and `graphical-session-pre.target`. Services can be made `PartOf=` either unit to let them run as long as or before, respectively, any graphical session is running *and* terminate them cleanly when exiting it, whether [Xorg](Xorg.md) or [Wayland](Wayland.md).

If Sway is the only window manager on a machine, then `graphical-session.target` may be sufficient even for Sway-specific services (like [swayidle](https://archlinux.org/packages/?name=swayidle) or [kanshi](Kanshi.md)); but otherwise, a more specific `sway-session.target` file can be used (such as the one provided by [sway-contrib](https://archlinux.org/packages/?name=sway-contrib)).

Additionally, services started by systemd need to be informed of the necessary environment variables; this is taken care of by a file in `/etc/sway/config.d/` provided by [sway](https://archlinux.org/packages/?name=sway), which should be processed if the note at the top of [#Configuration](Sway.md#configuration) has been followed. (But those environment variables should also be unset when exiting Sway, otherwise it or other services may fail to start after the first exit.)

All this can be done using [sway-systemd-git](https://aur.archlinux.org/packages/sway-systemd-git/) (AUR) or [uwsm](https://archlinux.org/packages/?name=uwsm) (which also take care of [#Working with systemd-oomd](Sway.md#working-with-systemd-oomd)), or manually.

> **Note:** [sway-services-git](https://aur.archlinux.org/packages/sway-services-git/) (AUR) has unit startup order issues. [\[5\]](https://github.com/swaywm/sway/wiki/Systemd-integration#running-sway-itself-as-a---user-service)

#### Manual setup

Add the following line to Sway's configuration file (for example, append the line to `~/.config/sway/config`, or add a new file to `/etc/sway/config.d/`):

`~/.config/sway/config`
```
...
...
...
exec_always systemctl --user start sway-session.target
```

This ensures that `sway-session.target` is activated whenever Sway starts, and *after* it has created the Wayland socket etc. Make sure to place that line after any commands that affect how systemd services would be started, which generally includes the `include /etc/sway/config.d/*` directive.

Then, arrange for the target to be stopped before Sway exits. Note that `systemctl --user stop sway-session.target` will not work, as the command returns before the services are done shutting down; consider creating a unit that `Conflicts=` with that, and [starting](Help/Reading.md#control-of-systemd-units) it instead [\[6\]](https://systemd.io/DESKTOP_ENVIRONMENTS/#startup-and-shutdown-best-practices).

Finally, link the desired services to `sway-session.target` or `graphical-session.target`:

- If an existing service file exists, you can [enable](Help/Reading.md#control-of-systemd-units) it, or (such as if that would not link to the right unit) run `systemctl --user add-wants sway-session.target foo.service`.
- You can find an example of creating a brand new service file at [kanshi#Manage kanshi with systemd](Kanshi.md#manage-kanshi-with-systemd).

### Working with systemd-oomd

[systemd-oomd(8)](https://man.archlinux.org/man/systemd-oomd.8) tracks resource usage by and kills entire [Cgroups](Cgroups.md) at once, not processes. This means that, by default, a single memory-hungry service will cause the entire Sway session to be terminated.[\[7\]](https://bugzilla.redhat.com/show_bug.cgi?id=1933494)

The solution is to start each application in its own cgroup. Some of the packages recommended in [#Manage Sway-specific daemons with systemd](Sway.md#manage-sway-specific-daemons-with-systemd), like [uwsm](https://archlinux.org/packages/?name=uwsm) or [sway-systemd-git](https://aur.archlinux.org/packages/sway-systemd-git/) (AUR), already take care of this. But it can also be accomplished manually by ensuring that applications are started via *systemd-run* (see [systemd-run(1)](https://man.archlinux.org/man/systemd-run.1)).

Instead of using a `swaymsg exec -- foo` command, create a script:

`~/.local/share/sway_exec_wrapper`
```
#!/usr/bin/env sh
exec systemd-run --user --ignore-failure --scope --unit "app-$1-$(uuidgen)" -- "$@"
```

and use `swaymsg exec ~/.local/share/exec_wrapper -- foo`.

> **Tip:** If [#Manage Sway-specific daemons with systemd](Sway.md#manage-sway-specific-daemons-with-systemd) has been followed, add `-p PartOf=graphical-session.target` to let the application exit cleanly when exiting Sway.

The `--ignore-failure` option is used, because a graphical application's unclean exit should not cause the system state to become "degraded"; `--scope` so that the initial process can fork without the entire application being closed *and* for Sway to assign the first window to the correct workspace. The `--unit` parameter is named according to [systemd's recommendations](https://systemd.io/DESKTOP_ENVIRONMENTS/#xdg-standardization-for-applications).

### Change screen resolution and/or layout after start

You can use the graphical programs [nwg-displays](https://archlinux.org/packages/?name=nwg-displays), [wdisplays](https://archlinux.org/packages/?name=wdisplays), [swayrandr-git](https://aur.archlinux.org/packages/swayrandr-git/) (AUR) or the terminal program [wlr-randr](https://archlinux.org/packages/?name=wlr-randr) to change the resolution, rotate and arrange displays or set the scaling factor.

### Create headless outputs

Create outputs not related to a physical video interface, HEADLESS-1, HEADLESS-2, etc.:

```
$ swaymsg create_output
```

Print a description of the new output:

```
$ swaymsg -pt get_outputs | grep -A 10 HEADLESS
```

Configure the new output with the `output` command, for example:

`~/.config/sway/config`
```
output HEADLESS-1 {
pos 1920,0
mode 1280x720@75Hz
}
```

### Change modifier to CapsLock and keep Super

To change the modifier key to `CapsLock` and keep the Super key functional on a US keyboard layout, create `~/.config/xkb/symbols/custom` with contents

`~/.config/xkb/symbols/custom`
```
xkb_symbols "basic" {
    include "us"
    name[Group1]= "English (US Custom)";
    key <CAPS> { [ Hyper_L ] };
    modifier_map Mod4 { Hyper_L };
    key <LWIN> { [ Super_L ] };
    modifier_map Mod5 { Super_L };
};
```

For other languages, edit the second and third lines. Then include this keyboard layout in your sway config near the top of the file:

`~/.config/sway/config`
```
input * xkb_layout custom
set $mod Mod4
set $super Mod5
```

### Access headless Sway session remotely using VNC

The following code can, for example, be run over SSH to start a headless Sway session and access it remotely over VNC.

[wayvnc](https://archlinux.org/packages/?name=wayvnc) is a VNC server for wlroots-based Wayland compositors and can serve a headless Sway session.

Start a headless Sway session by setting `WLR_BACKENDS` to `headless` and (optionally) `WLR_LIBINPUT_NO_DEVICES` to `1` (see the [FAQ of wayvnc](https://github.com/any1/wayvnc/blob/master/FAQ.md)):

```
$ WLR_BACKENDS=headless WLR_LIBINPUT_NO_DEVICES=1 sway
```

> **Tip:** Append `&` to the end of the command to run it in the background.

Now, run `wayvnc` to serve the VNC server:

```
$ WAYLAND_DISPLAY=wayland-1 wayvnc
```

> **Note:** By default, [wayvnc](https://archlinux.org/packages/?name=wayvnc) will listen on localhost port 5900 only. This can be configured (see `man wayvnc`). You might want to consider forwarding the port as described in [OpenSSH#Forwarding other ports](OpenSSH/tips-and-tricks.md#forwarding-other-ports). By default, [wayvnc](https://archlinux.org/packages/?name=wayvnc) uses **no encryption** and **no authentication**!

### Output hotplug hook

If you want to do something when an output is connected or disconnected, look at [kanshi](Kanshi.md).

## Troubleshooting

### Application launchers

> **Tip:** Sway's wiki also has a [list of known application launchers](https://github.com/swaywm/sway/wiki#program-launchers).

The following [application launchers](List_of_applications/Other/desktop-environments.md#application-launchers) are known to work well with Sway:

- [wmenu](https://archlinux.org/packages/?name=wmenu) or [bemenu](https://archlinux.org/packages/?name=bemenu) are largely drop-in replacements for `dmenu`.
- [rofi](Rofi.md) now supports Wayland natively, but [wofi](https://archlinux.org/packages/?name=wofi) is still a good alternative.
- [fuzzel](https://archlinux.org/packages/?name=fuzzel) is an application launcher similar to rofi's *drun* mode.
- Any `dmenu` replacement can be combined with [j4-dmenu-desktop](https://archlinux.org/packages/?name=j4-dmenu-desktop)'s `--dmenu` option to make an equivalent of [i3-dmenu-desktop(1)](https://man.archlinux.org/man/i3-dmenu-desktop.1).
- [krunner(1)](https://man.archlinux.org/man/krunner.1) (from [plasma-workspace](https://archlinux.org/packages/?name=plasma-workspace)) can be used stand-alone.
- You can also [build your own](https://github.com/swaywm/sway/issues/1367) with a floating terminal and [fzf](https://archlinux.org/packages/?name=fzf).

[dmenu](https://archlinux.org/packages/?name=dmenu) and other non-Wayland launchers also function well in Sway, but run under [Xwayland](Wayland.md#xwayland) and suffer from an issue where they can become unresponsive if focus is moved to a native Wayland window.

If [Xwayland is enabled](Sway.md#xwayland) and [bemenu](https://archlinux.org/packages/?name=bemenu) does not run under Wayland by default (thus being subject to the above issues), set the `BEMENU_BACKEND=wayland` [environment variable](Environment_variables.md).

### Virtualization

Sway works with both [VirtualBox](VirtualBox.md) and [VMware](VMware.md) ESXi.

For Sway to work in [QEMU](QEMU.md), QEMU must be started with `-vga qxl`. See also [QEMU#qxl](QEMU/graphics-card.md#qxl).

#### Unable to start Sway from tty

For ESXi, you need to enable 3D support under the *Hardware Configuration > Video card settings*. See also [VMware#Enable 3D graphics on Intel, Optimus and AMD](VMware.md#enable-3d-graphics-on-intel-optimus-and-amd).

#### No visible cursor

When using certain graphics drivers (e.g. the VMSVGA graphics controller or the proprietary [NVIDIA](NVIDIA.md) driver), the cursor is invisible. This can be fixed by using software cursors as discussed in [\[8\]](https://github.com/swaywm/sway/issues/3814):

```
$ export WLR_NO_HARDWARE_CURSORS=1
```

### Sway socket not detected

Using a `swaymsg` argument, such as `swaymsg -t get_outputs`, will sometimes return the message:

```
sway socket not detected.
ERROR: Unable to connect to
```

when run inside a terminal multiplexer (such as [GNU Screen](GNU_Screen.md) or [tmux](Tmux.md)). This means `swaymsg` could not connect to the socket provided in your `SWAYSOCK`.

To view what the current value of `SWAYSOCK` is, type:

`$ env | grep -F "SWAYSOCK"`
```
SWAYSOCK=/run/user/1000/sway-ipc.1000.4981.sock
```

To work around this problem, you may try attaching to a socket based on the running sway process:

```
$ export SWAYSOCK=/run/user/$(id -u)/sway-ipc.$(id -u).$(pgrep -x sway).sock
```

To avoid this error, run the command outside of a multiplexer.

### Failed to connect to a Wayland server

Tmux creates local environment variables for each session (to see them type: `tmux show-environment`). Therefore, if you re-attach to a previous tmux session with [tmux-resurrect](https://github.com/tmux-plugins/tmux-resurrect) or [tmux-continuum](https://github.com/tmux-plugins/tmux-continuum), or your tmux server runs before sway starts, the environment variables are outdated.

You can use `update-environment` to instruct tmux to update them whenever you attach to the session by adding the following to your `.tmux.conf`:

```
set-option -g update-environment "DISPLAY WAYLAND_DISPLAY SWAYSOCK SSH_AUTH_SOCK"
```

### Unable to retrieve socket path

Requesting messages from `swaymsg -t` on a tty may return the following message:

```
Unable to retrieve socket path
```

`SWAYSOCK` environment variable is set after launching Sway, therefore a workaround to this error is to request `swaymsg -t [message]` in a terminal inside Sway.

### Keybindings and keyboard layouts

By default, if you are using more than one keyboard layout, e.g. `input * xkb_layout "us,ru"`, bindings may become broken when you switch on some secondary layout.

Thanks to <https://github.com/swaywm/sway/pull/3058>, all you need is to add `--to-code` key to sensitive `bindsym` lines like this:

```
bindsym --to-code {
  $mod+$left focus left
  $mod+$down focus down
  $mod+$up focus up
  $mod+$right focus right
}
```

Alternatively you can create a variable `set $mybind bindsym --to-code` and then replace all instances of `bindsym` with `$mybind` like so: `$mybind $mod+w thing`

### Java applications

Some Java-based applications will display blank screen when opened, for example any JetBrains editor such as IntelliJ, CLion, or PyCharm. To mitigate this, the application can be started with the `_JAVA_AWT_WM_NONREPARENTING` environment variable set to `1`.

If you start the application from a launcher like [Rofi](Rofi.md) or [dmenu](Dmenu.md), you might want to modify the application desktop entry as shown in [Desktop entries#Modify environment variables](Desktop_entries.md#modify-environment-variables).

Some issues with Java applications have been fixed in OpenJDK 11 and Sway 1.5. However, certain applications require additional configuration to use newer versions of OpenJDK, in the case of Android Studio you must set `STUDIO_JDK=/usr/lib/jvm/java-11-openjdk/`. [\[9\]](https://github.com/swaywm/sway/issues/5414)

The JRE has a hardcoded list of known window managers in which Sway is not present. If you experience grey panels, mislocated menus, or improperly resized windows, see [Java#Impersonate another window manager](Java.md#impersonate-another-window-manager).

### Scroll on border

If using the mouse scroll wheel on an application's border crashes sway, you could use `border none` for the `app_id` (e.g. Firefox).

### Program cannot open display

If a program crashes on start with the error message "cannot open display", it is likely that the program you are using is an X11 program. You can use the Xwayland compatibility layer to run X11 programs under Wayland, see [#Xwayland](Sway.md#xwayland) for details.

### Mouse not working in WINE applications

When running programs, WINE expects a primary monitor to be set, which can cause issues (such as clicks not registering) as Wayland has no concept of a primary monitor. Instead, you can specify a primary monitor for Xwayland to use via [xrandr](Xrandr.md) by adding this line to your Sway configuration:

`~/.config/sway/config`
```
...
exec_always xrandr --output XWAYLAND0 --primary
...
```

For this to work your display position offset needs to be 0,0 because of a bug [\[10\]](https://github.com/swaywm/sway/issues/6651) in sway.

Note that XWAYLAND0 (or any XWAYLAND display name) may not represent your monitor, and may be susceptible to change in different sessions. Instead, you can specify the first XWAYLAND display using this line instead:

```
exec_always xrandr --output $(xrandr | grep -m 1 XWAYLAND | awk '{print $1;}') --primary
```

You may need to adjust these lines to suit your needs. You can find out which displays are mapped to what names by using the `xrandr` command with no arguments.

> **Note:** Xwayland will recognize any newly connected monitors (including those that were turned off and on again) as entirely new displays. If this happens to your "primary monitor", it will no longer be considered primary.

### Flickering in games with NVIDIA GPUs

Although proprietary graphics drivers like NVIDIA are [officially not supported](https://github.com/swaywm/sway/wiki#nvidia-users), it is possible to use them, even for gaming. If you choose to do so, you may encounter flickering on the upper half of the screen, which can be worked around by replacing [wlroots0.19](https://aur.archlinux.org/packages/wlroots0.19/) (AUR) with [wlroots-nvidia](https://aur.archlinux.org/packages/wlroots-nvidia/) (AUR), or manually compiling your own version with the patch.

### System freezes when toggling output power on hybrid NVIDIA setups

On hybrid-GPU laptops with an external monitor connected to the NVIDIA GPU, using `swaymsg "output * power off"` (e.g. via [swayidle](https://archlinux.org/packages/?name=swayidle)) can deadlock `nvidia-modeset`, freezing the whole desktop. Confirm with `journalctl -b -1 -g "blocked for more than"`: a `task sway state:D ... blocked on a semaphore likely last held by task nvidia-modeset` line means this is the cause. Workaround: avoid powering off NVIDIA-attached outputs, e.g. target only the integrated GPU's output or suspend the system instead. See [wlroots#2474](https://github.com/swaywm/wlroots/issues/2474).

### Screencast / WebRTC not working

Make sure to have this in you config:

```
include /etc/sway/config.d/*
```

However, some git packages from the aur don't provide /etc/sway/config.d at all. In that case, add to your config:

```
exec dbus-update-activation-environment DISPLAY I3SOCK SWAYSOCK WAYLAND_DISPLAY XDG_CURRENT_DESKTOP=sway
```

## See also

- [GitHub project](https://github.com/swaywm/sway)
- [Sway user-maintained wiki](https://github.com/swaywm/sway/wiki)
- [Website](https://swaywm.org)
- [Announcing the release of sway 1.0](https://drewdevault.com/2019/03/11/Sway-1.0-released.html)
