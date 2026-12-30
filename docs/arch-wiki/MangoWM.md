---
title: "MangoWM"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/MangoWM"
license: "GFDL-1.3-or-later"
categories: ["Wayland compositors"]
revision: 888038
updated: "2026-10-16"
---

# MangoWM

[Mango](https://mangowm.github.io) is a modern, lightweight, high-performance tiling Wayland compositor built on [dwl](Dwl.md) — crafted for speed, flexibility, and a customizable desktop experience.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [mangowm](https://archlinux.org/packages/?name=mangowm) package.

## Starting

Select *Mango* from the menu in a [display manager](Display_manager.md) or run `mango` from a [tty](Getty.md).

### LXQT

See [LXQt#Wayland session](LXQt.md#wayland-session).

## Configuration

The system-wide mango configuration file is `/etc/mango/config.conf` while user configuration is `~/.config/mango/config.conf`:

### Creating the configuration file

First, run the following to create the directory needed in the next step:

```
$ mkdir -p ~/.config/mango/
```

Whenever started, mango will attempt to use whatever custom settings are contained in `~/.config/mango/config.conf`, then fall back to `/etc/mango/config.conf`. The user configuration file is not created by default, so copy the template file:

```
$ cp /etc/mango/config.conf ~/.config/mango/
```

### Autostart

Adding `exec_once` or `exec` commands in configuration file can execute a command or script at startup. For example:

```
exec_once=waybar

exec=bash ~/.config/mango/reload-settings.sh
```

`exec_once` command runs only once when mango starts.

`exec` command runs every time the config is reloaded.

### Screen sharing

To setup [PipeWire](PipeWire.md) screen sharing [install](Help/Reading.md#installation-of-packages) the [xdg-desktop-portal-wlr](https://archlinux.org/packages/?name=xdg-desktop-portal-wlr) package.

If the portal does not start automatically try autostarting `/usr/lib/xdg-desktop-portal-wlr`.

## Troubleshooting

### Fixing misbehaving Java applications

See [Java#Gray window, applications not resizing with WM, menus immediately closing](Java.md#gray-window-applications-not-resizing-with-wm-menus-immediately-closing).

## See also

- [bemenu](https://github.com/Cloudef/bemenu) - A Wayland native alternative to [dmenu](Dmenu.md).
- An [introduction](https://mangowm.github.io/docs/) to *mango*.
- *Mango* [git](Git.md) [repository](https://github.com/mangowm/mango).
