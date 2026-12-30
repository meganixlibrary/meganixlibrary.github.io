---
title: "Xorg/Keyboard configuration"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Xorg/Keyboard_configuration"
license: "GFDL-1.3-or-later"
aliases: ["Configuring keyboard layouts in X", "Keyboard configuration in Xorg", "X keyboard layout"]
categories: ["X server", "Keyboard configuration"]
revision: 887024
updated: "2026-10-06"
---

# Xorg/Keyboard configuration

**Related articles**

- [X keyboard extension](../X_keyboard_extension.md)
- [Linux console/Keyboard configuration](../Linux_console/Keyboard_configuration.md)
- [Extra keyboard keys](../Extra_keyboard_keys.md)
- [Xorg](../Xorg.md)
- [Keyboard shortcuts](../Keyboard_shortcuts.md)

This article describes the basics of [Xorg](../Xorg.md) keyboard configuration. For advanced topics such as keyboard layout modification or additional key mappings, see [X keyboard extension](../X_keyboard_extension.md) or [Extra keyboard keys](../Extra_keyboard_keys.md) respectively.

The Xorg server uses the [X keyboard extension](../X_keyboard_extension.md) (XKB) to define keyboard layouts. Optionally, [xmodmap](../Xmodmap.md) can be used to access the internal keymap table directly, although this is not recommended for complex tasks. Also [systemd](../Systemd.md)'s *localectl* can be used to define the keyboard layout for both the Xorg server and the virtual console.

> **Note:** XKB options can be overridden by the tools provided by some desktop environments such as [GNOME](../GNOME.md) and [Plasma](../KDE/installation.md#plasma).

## Viewing keyboard settings

You can use the following command to see the actual XKB settings:

`$ setxkbmap -print -verbose 10`
```
Setting verbose level to 10
locale is C
Applied rules from evdev:
model:      evdev
layout:     us
options:    terminate:ctrl_alt_bksp
Trying to build keymap using the following components:
keycodes:   evdev+aliases(qwerty)
types:      complete
compat:     complete
symbols:    pc+us+inet(evdev)+terminate(ctrl_alt_bksp)
geometry:   pc(pc104)
xkb_keymap {
        xkb_keycodes  { include "evdev+aliases(qwerty)" };
        xkb_types     { include "complete"      };
        xkb_compat    { include "complete"      };
        xkb_symbols   { include "pc+us+inet(evdev)+terminate(ctrl_alt_bksp)"    };
        xkb_geometry  { include "pc(pc104)"     };
};
```

### Third party utilities

There are some "unofficial" utilities which allow to print specific information about the currently used keyboard layout.

- [xkb-switch-git](https://aur.archlinux.org/packages/xkb-switch-git/) (AUR):

`$ xkb-switch`
```
us
```

- [xkblayout-state-git](https://aur.archlinux.org/packages/xkblayout-state-git/) (AUR):

`$ xkblayout-state print "%s"`
```
de
```

## Setting keyboard layout

Keyboard layout in Xorg can be set in multiple ways. Here is an explanation of used options:

- `XkbModel` selects the keyboard model. This has an influence only for some extra keys your keyboard might have. The safe fallback are `pc104` (ANSI) or `pc105` (ISO). But for instance laptops usually have some extra keys, and sometimes you can make them work by simply setting a proper model.
- `XkbLayout` selects the keyboard layout. Multiple layouts may be specified in a comma-separated list, e.g. if you want to quickly switch between layouts.
- `XkbVariant` selects a specific layout variant available for the `XkbLayout`. For instance, the default `sk` (Slovak) variant is `qwertz`, but you can manually specify `qwerty`, etc.
- `XkbOptions` contains some extra options (comma-separated). Used for specifying layout switching, notification LED, compose mode etc. See the [#Frequently used XKB options](Keyboard_configuration.md#frequently-used-xkb-options) section for examples.

> **Note:** You must specify as many variants as the number of specified layouts. If you want the default variant, specify an empty string as the variant (the comma must stay). For example, to have the default `us` layout as primary and the `dvorak` variant of `us` layout as secondary, specify `us,us` as `XkbLayout` and `,dvorak` as `XkbVariant`.

The layout name is usually a [2-letter country code](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2#Officially_assigned_code_elements). To see a full list of keyboard models, layouts, variants and options, along with a short description, open `/usr/share/X11/xkb/rules/evdev.lst`. Alternatively, you may use one of the following commands to see a list without a description:

- `localectl list-x11-keymap-models`
- `localectl list-x11-keymap-layouts`
- `localectl list-x11-keymap-variants [layout]`
- `localectl list-x11-keymap-options`

Examples in the following subsections will have the same effect, they will set `pc104` model, `cz` as primary layout, `us` as secondary layout, `dvorak` variant for `us` layout and the `Super+Space` combination for switching between layouts. See [xkeyboard-config(7)](https://man.archlinux.org/man/xkeyboard-config.7) for more detailed information.

> **Note:** [Fcitx](../Fcitx.md)/[IBus](../IBus.md) users may find these methods not working, or just work for a while, since they will try to control keyboard layout. Fcitx users need to set the first input method to be `Keyboard - layout`. See [Fcitx#Input methods configuration](../Fcitx.md#input-methods-configuration). IBus users need to enable "Use system keyboard layout" option in Preference -> Advanced if using X configuration files, or manually specify the layout if using setxkbmap.

### Using X configuration files

> **Note:** `xorg.conf` is parsed by the X server at start-up. To apply changes, restart X.

The syntax of X configuration files is explained in [Xorg#Configuration](../Xorg.md#configuration). This method creates system-wide configuration which is persistent across reboots.

Here is an example:

`/etc/X11/xorg.conf.d/00-keyboard.conf`
```
Section "InputClass"
        Identifier "system-keyboard"
        MatchIsKeyboard "on"
        Option "XkbLayout" "cz,us"
        Option "XkbModel" "pc104"
        Option "XkbVariant" ",dvorak"
        Option "XkbOptions" "grp:win_space_toggle"
EndSection
```

#### Using localectl

For convenience, the tool *localectl* may be used instead of manually editing X configuration files. It will save the configuration in `/etc/X11/xorg.conf.d/00-keyboard.conf`, this file should not be manually edited, because *localectl* will overwrite the changes on next start.

The usage is as follows:

```
# localectl [--no-convert] set-x11-keymap layout [model [variant [options]]]
```

To set a *model*, *variant* or *options*, all preceding fields need to be specified, but the preceding fields can be skipped by passing an empty string with `""`. Unless the `--no-convert` option is passed, the specified keymap is also converted to the closest matching console keymap and applied to the [console configuration](../Linux_console/Keyboard_configuration.md) in `vconsole.conf`. See [localectl(1)](https://man.archlinux.org/man/localectl.1) for more information.

To create a `/etc/X11/xorg.conf.d/00-keyboard.conf` like the above:

```
# localectl --no-convert set-x11-keymap cz,us pc104 ,dvorak grp:win_space_toggle
```

> **Tip:** *localectl* additionally writes the keyboard configuration to `/etc/vconsole.conf` using variables `XKBLAYOUT`, `XKBMODEL`, `XKBVARIANT` and `XKBOPTIONS`, [\[1\]](https://github.com/systemd/systemd/blob/v253/src/locale/localed-util.c#L308-L311) but the Xorg server does not read them from that file.

### Using setxkbmap

> **This article or section needs expansion.** **Reason:** Udev also comes into play (for example when plugging in a keyboard), undoing changes by *setxkbmap* (Discuss in [Talk:Xorg/Keyboard configuration#Persisting layout when USB keyboard connected](https://wiki.archlinux.org/title/Talk:Xorg/Keyboard_configuration#Persisting_layout_when_USB_keyboard_connected))

*setxkbmap* sets the keyboard layout for the current X session only, but can be made persistent in [xinitrc](../Xinit.md#xinitrc) or [xprofile](../Xprofile.md). This overrides system-wide configuration specified following [#Using X configuration files](Keyboard_configuration.md#using-x-configuration-files).

The usage is as follows (see [setxkbmap(1)](https://man.archlinux.org/man/setxkbmap.1)):

```
$ setxkbmap [-model xkb_model] [-layout xkb_layout] [-variant xkb_variant] [-option xkb_options]
```

> **Note:** *setxkbmap* adds options specified in the command line to the options that were set before (as saved in root window properties). If you want to replace all previously specified options, use the `-option` flag with an empty argument first.

To change just the layout (`-layout` is the default flag):

```
$ setxkbmap xkb_layout
```

For multiple customizations:

```
$ setxkbmap -model pc104 -layout cz,us -variant ,dvorak -option grp:win_space_toggle
```

## Frequently used XKB options

### Switching between keyboard layouts

To be able to easily switch keyboard layouts, first specify multiple layouts between which you want to switch (the first one is the default). Then specify a key (or key combination), which will be used for switching. For example, to switch between a US and a Swedish layout using the `CapsLock` key, use `us,se` as an argument of `XkbLayout` and `grp:caps_toggle` as an argument of `XkbOptions`. The number of `XkbLayout`s should match that of the `XkbVariant`s — if you want to switch solely between different variants, then duplicate the layout accordingly (e.g. `de,de`).

The list of available layouts (and variants) can be found in [xkeyboard-config(7) § LAYOUTS](https://man.archlinux.org/man/xkeyboard-config.7#LAYOUTS). The key combinations available for layout switching are listed in [xkeyboard-config(7) § Switching to another layout](https://man.archlinux.org/man/xkeyboard-config.7#Switching_to_another_layout).

Note that the `grp:alts_toggle` option is [unreliable](https://gitlab.freedesktop.org/xkeyboard-config/xkeyboard-config/-/issues/43) and unlikely to be fixed; prefer other combinations.

#### Switch languages using Alt Shift

To set `Alt+Shift` as a layout shortcut, use `grp:alt_shift_toggle` in `XkbOptions`.

However, there is a [known issue](https://gitlab.freedesktop.org/xorg/app/setxkbmap/-/issues/10) with XKB that causes other shortcuts of the type `Alt+Shift+any_key` to break. Moreover, XKB may set the right `Alt` to be `AltGr` by default in some keyboard layouts, making `RAlt+RShift` not working for layout switching.

As a workaround, [sxhkd](../Sxhkd.md) may be used to switch layouts by adding the following to `sxhkdrc`:

```
Shift_L + Alt_L
    setxkbmap -query | grep -q 'fr' && setxkbmap us || setxkbmap fr,us
Shift_R + Alt_R
    setxkbmap -query | grep -q 'fr' && setxkbmap us || setxkbmap fr,us
```

Note that for some reason, `Alt` must be pressed before `Shift` to be detected by sxhkd.

### Terminating Xorg with Ctrl+Alt+Backspace

By default, the key combination `Ctrl+Alt+Backspace` is disabled. You can enable it by passing `terminate:ctrl_alt_bksp` to `XkbOptions`. This can also be done by binding a key to `Terminate_Server` in `xmodmap` (which undoes any existing `XkbOptions` setting). In order for either method to work, one also needs to have `DontZap` set to "off" in `ServerFlags`: since 2004 [\[2\]](https://www.x.org/archive/X11R6.8.0/doc/xorg.conf.5.html) this is the default.

### Swapping Caps Lock with Left Control

To swap Caps Lock with Left Control key, add `ctrl:swapcaps` to `XkbOptions`. Run the following command to see similar options along with their descriptions:

```
$ grep -E "(ctrl|caps):" /usr/share/X11/xkb/rules/evdev.lst
```

### Enabling mouse keys

[Mouse keys](https://en.wikipedia.org/wiki/Mouse_keys), not to be confused with the keys of the mouse, is disabled by default and has to be manually enabled by passing `keypad:pointerkeys` to `XkbOptions`. This will make the `Shift+NumLock` shortcut toggle mouse keys.

See also [X keyboard extension#Mouse control](../X_keyboard_extension.md#mouse-control) for advanced configuration.

### Configuring AltGr

The AltGr ([Alternate Graphic](https://en.wikipedia.org/wiki/AltGr_key#History)) key can be used to access additional characters and symbols on a keyboard. It functions as a modifier key similar to Shift but provides access to a third level of key mappings. Note that mapping levels work as follows:

- 1st Level: Default layer of keys (no modifier).
- 2nd Level: Accessed by pressing the Shift key, providing secondary characters (e.g. capitalization) or symbols (e.g. @ symbol).
- 3rd Level: Accessed by pressing the AltGr key, allowing access to additional characters or symbols not available on the 1st and 2nd levels.

2nd level characters are usually printed on keyboard keys and are easy to find. On the other hand, to check the characters on additional levels, you can use `xmodmap -pk` or look up your keyboard mapping on `/usr/share/X11/xkb/symbols`.

### Configuring compose key

The [Compose key](https://en.wikipedia.org/wiki/Compose_key) is the first key used in a short sequence of keystrokes that inserts alternate characters not available in a user's keyboard layout. This is useful for typing letters and accents from other languages, as well as less common symbols.

The `Compose` key differs from the `AltGr` key in that it is not a modifier key that is pressed and held to switch to an alternate layer of the keyboard layout; instead, the user presses and releases the `Compose` key to activate the character selection state, then types a character's associated key sequence to insert it. Once the insertion is complete, the character selection state automatically deactivates. Key sequences can be predefined defaults or custom assignments.

For example: pressing `Compose` `'` `e` produces `é`, or `Compose` `-` `-` `-` will produce an "em dash": `—`.

Although the `Compose` key is not included on most keyboards, it can be assigned to an existing key. For instance, to convert the `Menu` key to a `Compose` key, use the [Desktop environment](../Desktop_environment.md) configuration, or pass `compose:menu` to `XkbOptions` (or [setxkbmap](Keyboard_configuration.md#using-setxkbmap): `setxkbmap -option compose:menu`). Allowed key substitutions are defined in `/usr/share/X11/xkb/rules/evdev.lst`:

```
$ grep "compose:" /usr/share/X11/xkb/rules/evdev.lst
```

If the desired mapping is not found in that file, an alternative is to use [xmodmap](../Xmodmap.md) to map the desired key to the `Multi_key` keysym, which acts as a compose key by default (note that *xmodmap* settings are reset by *setxkbmap*).

#### Key combinations

The default combinations for the compose keys depend on the [locale](../Locale.md) configured for the session and are stored in `/usr/share/X11/locale/used_locale/Compose`, where `used_locale` is for example `en_US.UTF-8`.

You can define your own compose key combinations by copying the default file to `~/.XCompose` and editing it. Alternatively, create an empty `~/.XCompose` and include the default one using `include "%L"`, for example:

`~/.XCompose`
```
include "%L"

<Multi_key> <g> <a> : "α"
<Multi_key> <g> <b> : "β"
<Multi_key> <g> <g> : "γ"
```

The compose key (denoted as `<Multi_key>` in the `~/.XCompose` file) works with any of the thousands of valid Unicode characters, including those outside the Basic Multilingual Plane. Take a look at the [Compose(5)](https://man.archlinux.org/man/Compose.5) man page, it explains the format of the XCompose files.

However, GTK does not use [XIM](https://en.wikipedia.org/wiki/X_Input_Method) by default and therefore does not follow `~/.XCompose` keys. This can be fixed by forcing GTK to use XIM by configure the [graphical environment variables](../Environment_variables.md#graphical-environment) `GTK_IM_MODULE=xim` and/or `XMODIFIERS="@im=none"`.

> **Tip:** XIM is very old, you might have better luck with other input methods such as [IBus](../IBus.md) and [Fcitx5](../Fcitx5.md); see [Input method](../Input_method.md) for details.

> **Note:** XIM will prevent insertion of Unicode characters with the `Ctrl+Shift+u` combination.

### Currency sign on other key

Most European keyboards have a Euro sign (€) printed on on the `5` key. For example, to access it with `Alt+5`, use the `lv3:ralt_switch` and `eurosign:5` options.

The Rupee sign (₹) can be used the same way with `rupeesign:4`.

### Switching state immediately when Caps Lock is pressed

Those who prefer typing capital letters with the Caps Lock key may experience a short delay when Caps Lock state is switched, resulting in two or more capital letters (e.g. *THe*, *ARch LInux*). This occurs because Caps Lock is enabled immediately once the Caps Lock key is pressed, but is only disabled upon release of the second key-press. This behaviour [stems from typewriters](https://en.wikipedia.org/wiki/Caps_lock#History) where a Caps Lock function was achieved by physically locking the shifted typebars in place, and the release of a shift key-press was the action that caused the release of the lock.

Some more popular operating systems have removed this behaviour, either voluntarily (as it can be confusing to some) or by mistake, however this is a question of preference. Bug reports have been filed on the Xserver bug tracker, as there is currently no easy way to switch to the behaviour reflected by those other operating systems. For anyone who would like to follow up the issue, bug reports and latest working progress can be found at [\[3\]](https://bugs.freedesktop.org/show_bug.cgi?id=27903) and [\[4\]](https://gitlab.freedesktop.org/xorg/xserver/issues/312).

#### Workaround

First, export your keyboard configurations to a file:

```
$ xkbcomp -xkb $DISPLAY xkbmap
```

In the file *xkbmap*, locate the Caps Lock section which begins with *key \<CAPS>*:

```
 key <CAPS> {         [       Caps_Lock ] };
```

and replace whole section with the following code:

```
key <CAPS> {
    repeat=no,
    type[group1]="ALPHABETIC",
    symbols[group1]=[ Caps_Lock, Caps_Lock],
    actions[group1]=[ LockMods(modifiers=Lock), Private(type=3,data[0]=1,data[1]=3,data[2]=3)]
};
```

Save and reload keyboard configurations:

```
$ xkbcomp -w 0 xkbmap $DISPLAY
```

Consider making it a service launching after X starts, since reloaded configurations do not survive a system reboot.

## One-click key functions

To assign an additional one-click function to a modifier key, you can use [xcape](https://archlinux.org/packages/?name=xcape). For example it is possible to have `CapsLock` work as `Escape` when pressed alone, and as `Control` when used with another key. First set the `Control` swapping using [setxkbmap](Keyboard_configuration.md#swapping-caps-lock-with-left-control) as mentioned earlier, and *xcape* to set the `Escape` association:

```
$ xcape -e 'Caps_Lock=Escape'
```

You can set multiple associations separated with a semicolon, e.g.: `Caps_Lock=Escape;Shift_L=Escape`.

If you hold a key for longer than the timeout value (default 500 ms), *xcape* will not generate a key event.

> **Note:** *xcape* works by grabbing the key, so it cannot coexist with other bindings already placed on that same key. If you need a key to keep its existing bindings (e.g. window-manager shortcuts) *and* gain a one-click function on a lone tap, see [#Lone tap of a key that already has other bindings](Keyboard_configuration.md#lone-tap-of-a-key-that-already-has-other-bindings) below for a non-grabbing alternative.

### Lone tap of a key that already has other bindings

The `xcape` approach above requires exclusive control of the key: it grabs/remaps it, so anything else already bound to that key (window-manager shortcuts, a global-shortcut daemon, etc.) stops working. When that trade-off isn't acceptable — for example, using `Super` both for normal window- manager bindings *and* as a one-click "open the menu" key — grabbing isn't an option, because there can only be one exclusive owner of the key.

The alternative is to not grab the key at all: passively observe raw keyboard events via the X11 RECORD extension, detect a lone tap (press immediately followed by release, with no other key in between, inside a short timeout), and only then fire the desired action — in this example, opening the LXQt panel menu over D-Bus. Because RECORD observes rather than grabs, every other binding already on the key keeps working untouched.

> **Note:** This example targets an LXQt session running Openbox as its window manager (e.g. the "LXQt - Openbox" session available on Arch and Arch-based distributions) and triggers the menu over D-Bus. The detection technique (RECORD extension, lone-tap logic) is generic and not tied to LXQt, Openbox, or D-Bus — adapt the final action to whatever the key should trigger. It does not apply to Wayland sessions; see `lxqt-qdbus openmenu` in *lxqt-wayland-session* for the Wayland equivalent of opening the LXQt menu.

#### Detection script

Install [python-xlib](https://archlinux.org/packages/?name=python-xlib). Save as `~/.local/bin/super-key-monitor.py`:

`~/.local/bin/super-key-monitor.py`
```
#!/usr/bin/env python3
"""Monitor Super_L alone press and trigger the fancymenu via XRecord."""
from Xlib import display, X
from Xlib.ext import record
from Xlib.protocol import rq
import subprocess
import sys

SUPER_L_KEYCODE = 133   # run `xev` and tap left-Super to confirm on your kbd

def main():
    local_dpy = display.Display()
    record_dpy = display.Display()

    if not record_dpy.has_extension('RECORD'):
        print("RECORD extension not available", file=sys.stderr)
        sys.exit(1)

    super_pressed = False
    other_pressed = [False]

    def callback(reply):
        nonlocal super_pressed
        if reply.category != record.FromServer:
            return
        if reply.client_swapped:
            return
        if not len(reply.data) or reply.data[0] < 2:
            return
        data = reply.data
        while len(data):
            event, data = rq.EventField(None).parse_binary_value(
                data, record_dpy.display, None, None
            )
            if event.type == X.KeyPress:
                if event.detail == SUPER_L_KEYCODE:
                    super_pressed = True
                    other_pressed[0] = False
                elif super_pressed:
                    other_pressed[0] = True
            elif event.type == X.KeyRelease:
                if event.detail == SUPER_L_KEYCODE:
                    if super_pressed and not other_pressed[0]:
                        subprocess.Popen(['/home/USER/.local/bin/show-fancymenu.sh'])
                    super_pressed = False
                    other_pressed[0] = False

    ctx = record_dpy.record_create_context(
        0,
        [record.AllClients],
        [{
            'core_requests': (0, 0),
            'core_replies': (0, 0),
            'ext_requests': (0, 0, 0, 0),
            'ext_replies': (0, 0, 0, 0),
            'delivered_events': (0, 0),
            'device_events': (X.KeyPress, X.KeyRelease),
            'errors': (0, 0),
            'client_started': False,
            'client_died': False,
        }]
    )

    print("Monitoring Super_L...", flush=True)
    record_dpy.record_enable_context(ctx, callback)
    record_dpy.record_free_context(ctx)

if __name__ == '__main__':
    main()
```

The script attaches an X11 RECORD context, watches for `KeyPress`/ `KeyRelease` on the `Super_L`/`Super_R` keysyms, and fires only when a release follows a press with no intervening key — i.e. a lone tap, not a modifier chord. On a qualifying tap it runs the trigger script below.

> **Note:** The keycode `133` is the typical left-`Super` keycode on most keyboards, but confirm it on yours by running `xev` and tapping the key — adjust `SUPER_L_KEYCODE` (and add `SUPER_R_KEYCODE` similarly) if different.

#### Trigger script

Save as `~/.local/bin/show-fancymenu.sh` and make executable (`chmod +x`):

`~/.local/bin/show-fancymenu.sh`
```
#!/bin/bash
PANEL_BUS=$(busctl --user list 2>/dev/null | awk '/lxqt-panel/{print $1}' | while read bus; do
    busctl --user tree "$bus" 2>/dev/null | grep -q 'fancymenu/show_hide' && echo "$bus" && break
done)
busctl --user call "$PANEL_BUS" /global_key_shortcuts/panel/fancymenu/show_hide org.lxqt.global_key_shortcuts.client activated
```

This discovers `lxqt-globalkeysd`'s dynamic per-shortcut D-Bus connection at runtime, finds the one that owns the fancymenu's `show_hide` path, and calls it directly (the call is also discoverable generically via `busctl --user tree`/`list`; the documented `lxqt-qdbus` wrapper around the same call is Wayland-session-only, so the raw D-Bus call is used here for X11/Openbox sessions).

#### Autostart entry

Create `~/.config/autostart/super-key-monitor.desktop` so the monitor starts with the session — use the standard XDG autostart mechanism so it runs every login:

`~/.config/autostart/super-key-monitor.desktop`
```
[Desktop Entry]
Type=Application
Name=Super key monitor
Exec=python3 /home/USER/.local/bin/super-key-monitor.py
OnlyShowIn=LXQt;
Hidden=false
```

> **Warning:** Make sure `Hidden=false` (or the key is absent entirely) — if it is set to `Hidden=true`, the autostart entry is silently skipped and the monitor will not start on login.

#### Notes

- This gap was raised upstream; see [lxqt-globalkeys#259](https://github.com/lxqt/lxqt-globalkeys/issues/259) and the now-closed [lxqt#1605](https://github.com/lxqt/lxqt/issues/1605). The conclusion at the time was that combining `Super` with window-manager shortcuts is best left to the window manager — this is one way to do exactly that without modifying `lxqt-globalkeys` or Openbox.
- Tested on Arch + LXQt + Openbox; survives logout/login via the autostart entry above.
- A full writeup explaining why the RECORD-extension approach works, and how to adapt the keysym/timeout/D-Bus call for other setups, is available at: <https://gist.github.com/emr-rgb/8e8c843ca32cc0b4427a86a9733d3202>

## Adjusting typematic delay and rate

The *typematic delay* indicates the amount of time (typically in milliseconds) a key needs to be pressed and held in order for the repeating process to begin. After the repeating process has been triggered, the character will be repeated with a certain frequency (usually given in Hz) specified by the *typematic rate*. Note that these settings are configured separately for Xorg and [for the virtual console](../Linux_console/Keyboard_configuration.md#adjusting-typematic-delay-and-rate).

### Using xset

The tool *xset*, provided by [xorg-xset](https://archlinux.org/packages/?name=xorg-xset), can be used to set the typematic delay and rate for an active X server, though certain actions during runtime may cause the X server to reset these changes and revert instead to its *seat defaults*.

Usage:

```
$ xset r rate delay [rate]
```

For example to set a typematic delay to 200ms and a typematic rate to 30Hz, use the following command:

```
$ xset r rate 200 30
```

Issuing the command without specifying the delay and rate will reset the typematic values to their respective defaults; a delay of 660ms and a rate of 25Hz:

```
$ xset r rate
```

### Using xautocfg

[xautocfg](https://aur.archlinux.org/packages/xautocfg/) (AUR) can apply repeat rate settings for newly connected devices automatically. It watches for X11 events and applies repeat rate configuration to newly connected keyboards.

Adjust the configuration:

`~/.config/xautocfg.cfg`
```
[keyboard]

# repeat delay in ms
delay = 200

# repeat rate in Hz
rate = 30
```

If `graphical-session.target` is started by your window manager or desktop environment, enable the [systemd/User](../Systemd/User.md) `xautocfg.service`. Alternatively, launch `xautocfg` manually.

### Using AutoRepeat configuration option

To persist the configuration system-wide, change the *seat defaults* with an Xorg configuration file as described in [#Using X configuration files](Keyboard_configuration.md#using-x-configuration-files), and add a `AutoRepeat` section entry: [\[5\]](https://gitlab.freedesktop.org/xorg/xserver/-/commit/4f95d87d66b6a6e11aa8616c9242e0907ffee66b)

The parameters for `AutoRepeat` are `delay` and `interval` in milliseconds. If you like 25 Hz `rate` of *xset*, the corresponding `interval` 1000 / 25 = 40 milliseconds.

`/etc/X11/xorg.conf.d/00-keyboard.conf`
```
Section "InputClass"
        ...
        Option "AutoRepeat" "200 40"
        ...
EndSection
```

### Using XServer startup options

Another method of persisting the configuration is to pass the desired settings to the X server on its startup using the following options:

- `-ardelay milliseconds` - sets the autorepeat delay (length of time in milliseconds that a key must be depressed before autorepeat starts).
- `-arinterval milliseconds` - sets the autorepeat interval (length of time in milliseconds that should elapse between autorepeat-generated keystrokes).

See [Xserver(1)](https://man.archlinux.org/man/Xserver.1) for a full list of X server options and refer to your [display manager](../Display_manager.md) for information about how to pass these options.

## Manually crafting a new layout

To manually modify or create a layout, some low-level knowledge is needed.

To physical keys, numbers assigned by kernel. They are listed in `/usr/include/linux/input-event-codes.h`, provided [linux-api-headers](https://archlinux.org/packages/?name=linux-api-headers)—a dependency of [linux-headers](https://archlinux.org/packages/?name=linux-headers)—is installed, like this:

```
#define KEY_Q			16
#define KEY_W			17
...
#define KEY_LEFTBRACE		26
#define KEY_RIGHTBRACE		27
```

These values are used by libevdev. For [input remap utilities](../Input_remap_utilities.md) that rely on libevdev, key names are often these entries in lowercase, without the prefix `KEY_`. Xorg's "keycode" value is the one in the file `input-event-codes.h` + 8. (For example `KEY_Q` is 16. The X's keycode of the key printed "Q" 24.)

In XKB however, i.e. for X and Wayland, the key names look like `<AD11>` or `<TLDE>`. Most of them are easy to guess; for example if you have an Italian keyboard, just look at `/usr/share/X11/xkb/symbols/it`. It has the lines:

```
key <TLDE>  {[ backslash,        bar,        notsign,       brokenbar ]};
key <AD11>  {[    egrave,     eacute,    bracketleft,       braceleft ]};
```

When it is not sufficient, look at files in `/usr/share/X11/xkb/keycodes`, in particular the file `evdev`. These lines define the keycode for the key name.

```
<TLDE> = 49;
<AD11> = 34;
```

Finally, what are possible symbols that can be assigned to keys, like `notsign` or `brokenbar` in the above example? They are defined in `/usr/include/X11/keysymdef.h`

```
#define XK_brokenbar                     0x00a6  /* U+00A6 BROKEN BAR */
#define XK_notsign                       0x00ac  /* U+00AC NOT SIGN */
```

Some symbols with the prefix XF86 is listed in the separate file `/usr/include/X11/XF86keysym.h`.

```
#define XF86XK_MonBrightnessUp       0x1008ff02  /* Monitor/panel brightness */
```

This key is called `XF86MonBrightnessUp` in X. (Again rip off XK\_, but in such cases the middle of the name.)

## See also

- [Madduck guide on extending XKB](https://web.archive.org/web/20170825051821/http://madduck.net:80/docs/extending-xkb/) (archived at Wayback Machine)
- [How to modify a keyboard layout in Linux - Romano Giannetti's blog](https://rlog.rgtti.com/2014/05/01/how-to-modify-a-keyboard-layout-in-linux/)
