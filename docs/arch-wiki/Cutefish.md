---
title: "Cutefish"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Cutefish"
license: "GFDL-1.3-or-later"
categories: ["Desktop environments"]
revision: 870865
updated: "2026-04-11"
---

# Cutefish

Cutefish is a Desktop Environment written originally for the [CutefishOS](https://cutefish-ubuntu.github.io) project that has a focus on simplicity, beauty, and practicality. It is written using the [Qt5](Qt.md) framework to provide a simple, universal look and feel.

## Installation

Cutefish can be [installed](Help/Reading.md#installation-of-packages) with [cutefish-meta](https://aur.archlinux.org/packages/cutefish-meta/) (AUR).

## Starting

Cutefish can either be started with a display manager or manually from the console. The display manager included with Cutefish is [SDDM](SDDM.md).

### Graphically

[Enable](Help/Reading.md#control-of-systemd-units) `sddm.service`.

### Manually

The `cutefish-session` can be called from your [xinitrc](Xinit.md#xinitrc) or directly on the [startx](Xinit.md) command line.

## Configuration

Cutefish configuration can be done mainly in the settings application pinned on the dock.

### Keybindings

Cutefish does not natively support keybindings, but using the [sxhkd](Sxhkd.md) daemon we can add custom keybindings.

It can be started through a custom session:

`/usr/bin/cutefish-session-sxhkd`
```
#!/bin/bash
nohup sxhkd & 
cutefish-session
```

`/usr/share/xsessions/cutefish-session-sxhkd.desktop`
```
[Desktop Entry]
Type=Application
Exec=cutefish-session-sxhkd
TryExec=cutefish-session-sxhkd
Name=Cutefish Desktop (with sxhkd)
Keywords=session-sxhkd
Comment=session-sxhkd
```

`$HOME/.config/sxhkd/sxhkdrc`
```
ctrl + alt + t
    cutefish-terminal

super + d
    cutefish-launcher
```

### Terminal colorscheme

Cutefish Terminal does not natively have a built-in color scheme switcher. We can however edit the source code to include our own colorscheme.

Start with retrieving the [PKGBUILD](https://wiki.archlinux.org/title/PKGBUILD) for [cutefish-terminal](https://aur.archlinux.org/packages/cutefish-terminal/) (AUR) with the [ABS](https://wiki.archlinux.org/title/Arch_build_system).

[Edit](Help/Reading.md#append-add-create-edit) the theme, either in the building step or manually, which is either `Cutefish-Dark.colorscheme` or `Cutefish-Light.colorscheme` in `/path/to/the/sources/qmltermwidget/lib/color-schemes/`.

To avoid repeating this step at every update, it would be prudent to create a patch to reuse it afterwards.

## See also

- [CutefishOS](https://cutefish-ubuntu.github.io/)
- [CutefishOS Github](https://github.com/cutefishos/)
