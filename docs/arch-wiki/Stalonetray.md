---
title: "Stalonetray"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Stalonetray"
license: "GFDL-1.3-or-later"
categories: ["Eye candy"]
revision: 830143
updated: "2025-03-30"
---

# Stalonetray

Stalonetray is a stand-alone freedesktop.org and KDE system tray for the [X Window System](Xorg.md). It has full XEMBED support, minimal dependencies and works with virtually any EWMH-compliant window manager. Window managers that are reported to work well with stalonetray are: [FVWM](FVWM.md), [Openbox](Openbox.md), [Enlightenment](Enlightenment.md), [Compiz](Compiz.md), [Xmonad](Xmonad.md), [dwm](Dwm.md), and [awesome](Awesome.md).

## Installation

[Install](Help/Reading.md#installation-of-packages) [stalonetray](https://archlinux.org/packages/?name=stalonetray). Once installed, copy the `stalonetrayrc` file to your XDG configuration directory. It can also be placed directly in the home directory as `~/.stalonetrayrc`.

```
$ cp /etc/stalonetrayrc ~/.config/stalonetrayrc
```

## Configuration

### Openbox

To run Stalonetray in Openbox, `dockapp-mode` must be set to `simple`. This can be accomplished with either the command-line argument `--dockapp-mode simple` or by modifying `~/.stalonetrayrc`.

Openbox now treats the tray as the dock, and you can adjust its position by using the Openbox Configuration Tool. To run Stalonetray on start up, add the following to `~/.config/openbox/autostart`:

```
stalonetray --dockapp-mode simple &
```

See also [Stalonetray WM hints for OpenBox](https://stalonetray.sourceforge.net/wmhints.html#openbox)

## Troubleshooting

### Icons do not have the desired size

To force the size of the icons to be equal to icon_size, launch stalonetray with the following arguments:

```
stalonetray --icon-size=16 --kludges=force_icons_size
```

This will force the size of all icons to 16×16 pixels.

Alternatively, one could add the following to the configuration file:

```
icon_size 16
kludges force_icons_size
```

## See also

- <https://kolbusa.github.io/stalonetray/manpage.html> - Stalonetray manual page
