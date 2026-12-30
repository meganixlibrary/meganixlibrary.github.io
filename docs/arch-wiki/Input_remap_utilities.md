---
title: "Input remap utilities"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Input_remap_utilities"
license: "GFDL-1.3-or-later"
categories: ["Input devices", "Keyboard configuration", "Lists of software"]
revision: 876208
updated: "2026-05-23"
---

# Input remap utilities

In an X or Wayland environment, most remapping tasks can be completed with local XKB configuration, see [X keyboard extension#Local XKB folder](X_keyboard_extension.md#local-xkb-folder). For remapping keys in the linux console, see [Linux console/Keyboard configuration](Linux_console/Keyboard_configuration.md). For keyboards or devices that report incorrect keycodes, see [Map scancodes to keycodes](Map_scancodes_to_keycodes.md).

Some specialized configurations or behaviors use software daemons to translate input events. This page lists software that you can use to reconfigure input events from keyboards, mice and other hardware.

## Utilities

### evremap

[evremap](https://github.com/wez/evremap) ([evremap-git](https://aur.archlinux.org/packages/evremap-git/) (AUR)) — A keyboard input remapper for Linux/Wayland systems. This tool can do remap in a following way: remap the `CapsLock` key so that it produces `Ctrl` when held, but `Esc` if tapped and remap `n` keys to `m` keys. E.g.: `F3` to `Ctrl+c`, and `Alt+Left` to `Home`.

After installation, create a config file `/etc/evremap.toml` ([example](https://github.com/wez/evremap/blob/master/pixelbookgo.toml) from repo), or [edit](Systemd.md#editing-provided-units) `evremap.service` to point to your config. Then [start](Help/Reading.md#control-of-systemd-units) the service.

### evdevremapkeys

[evdevremapkeys](https://github.com/philipl/evdevremapkeys) ([evdevremapkeys-git](https://aur.archlinux.org/packages/evdevremapkeys-git/) (AUR)) — A daemon to remap key events on linux input devices. This tool can remap keyboard and mouse events. It can map to repeated actions (for example, do double click) and can generate them while button is pressed (for example, generate wheel up events while holding back button).

It is also possible to remap combo to combo, but this is not yet merged, and is available in pronobis fork. See [here](https://github.com/philipl/evdevremapkeys/issues/4#issuecomment-407684344).

### evsieve

[evsieve](https://github.com/KarsMulder/evsieve) ([evsieve](https://aur.archlinux.org/packages/evsieve/) (AUR)) — A low-level utility that can read events from Linux event devices (evdev) and write them to virtual event devices (uinput), performing simple manipulations on the events along the way. Works on Wayland. Evsieve is particularly intended to be used in conjunction with the evdev-passthrough functionality of Qemu.

### kbct

[kbct](https://github.com/samvel1024/kbct) ([kbct-git](https://aur.archlinux.org/packages/kbct-git/) (AUR)) — Keyboard Customization Tool for Linux. Despite its name, also supports mouse events. This tool allows you to map an event (keyboard or mouse button) to another event. You can define multiple "layers" — lists of maps depending of which modifier you press with an input key. Unfortunately, currently the kbct does not allow you to generate multi-button event. See [\[1\]](https://github.com/samvel1024/kbct/issues/13).

After installation, edit `/etc/kbct/config.yml` as required, then [start](Help/Reading.md#control-of-systemd-units) `kbct.service`.

### keyd

[keyd](https://github.com/rvaiya/keyd) ([keyd](https://archlinux.org/packages/?name=keyd)) — A key remapping daemon for Linux using a flexible system-wide daemon which remaps keys using kernel level input primitives (evdev, uinput). Keyd works in both graphical environments, like X11 and Wayland, and the Linux virtual console. Read the project's README for more information about how keyd compared to similar software.

### Input Remapper

[Input Remapper](https://github.com/sezanzeb/input-remapper/) ([input-remapper-git](https://aur.archlinux.org/packages/input-remapper-git/) (AUR)) — A utility that provides a GUI and a CLI to configure input devices remappings. Works with both X and Wayland.

### makima

[makima](https://github.com/cyber-sushi/makima) ([makima-bin](https://aur.archlinux.org/packages/makima-bin/) (AUR)) — Linux daemon to remap and create macros for keyboards, mice and controllers. Uses the evdev interface. Configured per device by placing `device_name.toml` files in `~/.config/makima`, and also supports per application configuration with `device_name::window_class.toml` (X11, Sway, Hyprland and Niri only).

### wtype

[wtype](https://github.com/atx/wtype) ([wtype](https://archlinux.org/packages/?name=wtype)) — xdotool type for [Wayland](Wayland.md) (requires compositor support for the [virtual keyboard protocol](https://github.com/atx/wtype/issues/45)).

### Other

- **Hawck** — A low-level key rebinding daemon.
  <https://github.com/snyball/Hawck> || [hawck-git](https://aur.archlinux.org/packages/hawck-git/) (AUR)

- **[IMWheel](IMWheel.md)** — A tool for X11 that can remap mouse wheel events depending on pressed modifier and individually per application.
  <https://imwheel.sourceforge.net/> || [imwheel](https://archlinux.org/packages/?name=imwheel)

- **[Interception-tools](Interception-tools.md)** — Yet another versatile tool, using various plug-ins.
  <https://gitlab.com/interception/linux/tools> || [interception-tools](https://archlinux.org/packages/?name=interception-tools)

- **wayland-mouse-mapper** — A small script for mapping mouse buttons to keystrokes on Wayland.
  <https://github.com/mathportillo/wayland-mouse-mapper> || not packaged? [search in AUR](https://aur.archlinux.org/packages/)

- **evmapy** — An evdev event mapper written in Python.
  <https://github.com/kempniu/evmapy> || not packaged? [search in AUR](https://aur.archlinux.org/packages/)

- **python-evdev** — A utility that allows you to read and write input events on Linux. An event can be a key or button press, a mouse movement or a tap on a touchscreen.
  <https://python-evdev.readthedocs.io/en/latest/> || [python-evdev](https://archlinux.org/packages/?name=python-evdev)

- **kanata** — A cross-platform, display server-agnostic keyboard remapper written in Rust.
  <https://github.com/jtroo/kanata> kanata || [kanata](https://aur.archlinux.org/packages/kanata/) (AUR)

- **kmonad** — An advanced keyboard remapping tool daemon.
  <https://github.com/kmonad/kmonad> || [kmonad](https://archlinux.org/packages/?name=kmonad)

- **noinputs** — A utility to list and disable ([inhibit](https://git.kernel.org/pub/scm/linux/kernel/git/dtor/input.git/commit/?h=next&id=6d59224fdcc532dd7292e3657d796b3728ec1e8e)) input devices.
  <https://gitlab.com/S410/noinputs> || [noinputs-git](https://aur.archlinux.org/packages/noinputs-git/) (AUR)

- **xremap** — Key remapper for X11 and Wayland using evdev and uinput.
  <https://github.com/xremap/xremap> || [multiple packages](https://aur.archlinux.org/packages?K=xremap)

- **keymapper** — A cross-platform context-aware key remapper (working in both X11 and Wayland).
  <https://github.com/houmain/keymapper> || [keymapper](https://aur.archlinux.org/packages/keymapper/) (AUR)

- **Keyshift** — Performance-oriented keyboard layering and remapping software for Linux.
  <https://github.com/hirak99/keyshift/> || [keyshift](https://aur.archlinux.org/packages/keyshift/) (AUR)

- [Mouse buttons#User tools](Mouse_buttons.md#user-tools) — A list of hardware-dependent utilities to configure mouse buttons.

## Testing

- [evtest](https://gitlab.freedesktop.org/libevdev/evtest) ([evtest](https://archlinux.org/packages/?name=evtest)) — A utility that can show you the button names when you press them, which can help when configuring remap utilities.
- [wev](https://git.sr.ht/~sircmpwn/wev) ([wev](https://archlinux.org/packages/?name=wev)) — A utility to view input events in wayland, similar to [xev](Keyboard_input.md#identifying-keycodes-in-xorg).

With `evsieve --input /dev/input/event* --print` you can see all events that are emitted on your computer.

Another approach of testing keyboard buttons is with online websites. Most of such testers cannot distinguish between left and right modifiers. One example that can is: <https://stendec.io/>
