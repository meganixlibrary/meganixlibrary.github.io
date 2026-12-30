---
title: "Wayfire"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Wayfire"
license: "GFDL-1.3-or-later"
categories: ["Wayland compositors"]
revision: 881450
updated: "2026-07-14"
---

# Wayfire

[Wayfire](https://wayfire.org/) is a 3D [wayland](Wayland.md) compositor, inspired by [Compiz](Compiz.md) and based on wlroots. It aims to create a customizable, extendable and lightweight environment without sacrificing its appearance.

## Installation

Wayfire can be [installed](Help/Reading.md#installation-of-packages) with the [wayfire](https://archlinux.org/packages/?name=wayfire) package. Additionally, install [wf-shell](https://archlinux.org/packages/?name=wf-shell) to add a taskbar and a wallpaper to it, and install [wcm](https://archlinux.org/packages/?name=wcm) to add a configuration GUI program.

To have a better experience, these packages below are also recommended:

- [mako](https://archlinux.org/packages/?name=mako): notifications
- [kanshi](https://archlinux.org/packages/?name=kanshi): multiple display support
- [swayidle](https://archlinux.org/packages/?name=swayidle) and [swaylock](https://archlinux.org/packages/?name=swaylock): screen locker

## Starting

Wayfire can be started by a [display manager](Display_manager.md) or with the command below:

```
$ wayfire
```

To specify a config file:

```
$ wayfire -c /path/to/config.ini
```

## Configuration

Download the default [config file](https://github.com/WayfireWM/wayfire/blob/master/wayfire.ini/), and save it as `~/.config/wayfire.ini` to start configuration. If you have installed [wcm](https://archlinux.org/packages/?name=wcm), then everything can be configured under GUI, or you will have to edit the config file with a text editor.

## See also

- [Wayfire's official wiki](https://github.com/WayfireWM/wayfire/wiki/Tutorial/)
