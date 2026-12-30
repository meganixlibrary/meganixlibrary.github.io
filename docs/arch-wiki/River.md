---
title: "River"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/River"
license: "GFDL-1.3-or-later"
categories: ["Wayland compositors"]
revision: 883263
updated: "2026-08-13"
---

# River

**Related articles**

- [river-classic](River-classic.md)
- [Wayland#Compositors](Wayland.md#compositors)

According to [River's homepage](https://isaacfreund.com/software/river):

River is a non-monolithic Wayland compositor. Unlike other Wayland compositors, river does not combine the compositor and window manager into one program. Instead, users can choose any window manager implementing the river-window-management-v1 protocol.

The stated goals for River is to make getting into Wayland development easier and to allow its "window managers" to be more experimental as they do not need to write a whole compositor. This also allows for things not normally possible with Wayland Compositors such as reloading configurations without closing all windows.

> **Note:** This page is about the non-monolithic version of River, if you are looking for the dynamic tiling version, look at [river-classic](River-classic.md).

## Installation

River is [installed](Help/Reading.md#installation-of-packages) with the [river](https://archlinux.org/packages/?name=river) package.

A separate window manager will need to be installed as well. See also [River's wiki](https://codeberg.org/river/wiki/src/branch/main/pages/wm-list.md) for a more comprehensive list of window managers.

### Stacking

- **Canoe** — Stacking window manager with a classic look and feel written in Rust.
  <https://github.com/roblillack/canoe> || [canoe](https://aur.archlinux.org/packages/canoe/) (AUR)

- **beansprout** — a primary/stack tiling layout inspired by dwm with a customizable ratio and primary count.
  <https://codeberg.org/beansprout/beansprout> || [beansprout](https://aur.archlinux.org/packages/beansprout/) (AUR)

### Tiling

- **rhine** — modular window manager for river.
  <https://codeberg.org/sivecano/rhine> || [rhine](https://aur.archlinux.org/packages/rhine/) (AUR)

- **Kwm** — Window manager inspired by [dwm](Dwm.md) with its built in bar.
  <https://github.com/kewuaa/kwm> || [kwm](https://aur.archlinux.org/packages/kwm/) (AUR)

### Other

- **Rill** — A minimalist scrolling window manager with simple animation.
  <https://codeberg.org/lzj15/rill> || [rill](https://aur.archlinux.org/packages/rill/) (AUR)

## Starting

River can be started by a [display manager](Display_manager.md) or with the command below.

```
$ river
```

River can be started with a specific window manager using the "c" argument.

```
$ river -c foo
```

## Configuration

River is configured through a executable shell file, by default it is located in `$XDG_CONFIG_HOME/river/init`. By default this is `~/.config/river/init`.

### Selecting a default window manager

A window manager can be made the default by appending it to River's configuration file.

### Autostart

Since the configuration is executed by [Bash](Bash.md), commands placed inside the configuration will be executed on start up: certain window managers also allow for autostarting in their configurations.

### Input configuration

Input configuration can be done in multiple ways. Some window managers support input configuration.

There are separate input managers such as [Channel](https://codeberg.org/Sivecano/channel) and [kwim](https://aur.archlinux.org/packages/kwim/) (AUR) that can be used.

If only the keyboard layout needs to be changed. Change the [environment variable](Environment_variables.md) `XKB_DEFAULT_LAYOUT` to the needed layout; example "gb" for UK keyboards.

## Troubleshooting

### Configuration file does nothing

This may be caused by the configuration file lacking execution permissions. See [File permissions and attributes](File_permissions_and_attributes.md).

### Screencast via WebRTC does not work

See [river-classic#Troubleshooting](River-classic.md#troubleshooting).

## See also

- [River protocols specifications](https://isaacfreund.com/docs/wayland/)
- [Example window manager](https://codeberg.org/river/tinyrwm)
- [River wiki](https://codeberg.org/river/wiki)
- [Official Codeberg repository](https://codeberg.org/river/river)
