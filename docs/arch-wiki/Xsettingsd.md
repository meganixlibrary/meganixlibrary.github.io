---
title: "Xsettingsd"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Xsettingsd"
license: "GFDL-1.3-or-later"
categories: ["Configuration files", "X server"]
revision: 821168
updated: "2024-11-22"
---

# Xsettingsd

**Related articles**

- [Desktop environment](Desktop_environment.md)
- [X resources](X_resources.md)
- [Window manager](Window_manager.md)

[Xsettingsd](https://codeberg.org/derat/xsettingsd) is a lightweight *xsettings* daemon which provides settings to [Xorg](Xorg.md) applications via the [XSETTINGS](https://specifications.freedesktop.org/xsettings-spec/latest/) specification.

Some desktop environments (such as [Plasma](KDE/installation.md#plasma) by default, or a [custom](Desktop_environment.md#custom-environments) one) do not include this. In such environments running an *xsettings* daemon is necessary for some applications (most notably [GTK](GTK.md)–, [Java](Java_Runtime_Environment_fonts.md#running-an-xsettings-daemon)– and [Wine](Wine.md)–based) to use the selected theme, cursor, font, and other settings.

## Installation

[Install](Help/Reading.md#installation-of-packages) [xsettingsd](https://archlinux.org/packages/?name=xsettingsd) or [xsettingsd-git](https://aur.archlinux.org/packages/xsettingsd-git/) (AUR).

## Configuration

[xsettingsd(1)](https://man.archlinux.org/man/xsettingsd.1) contains just brief intro, see [README](https://codeberg.org/derat/xsettingsd#configuration) for details.

An example configuration to *X FreeType* font rendering (you can use your preferred [config file path](https://codeberg.org/derat/xsettingsd/issues/35)):

`~/.config/xsettingsd/xsettingsd.conf`
```
Xft/Antialias   1
Xft/DPI         98304
Xft/Hinting     1
Xft/HintStyle   "hintfull"
Xft/lcdfilter   "lcddefault"
Xft/RGBA        "rgb"
```

> **Note:**
> - `Xft/DPI` is your DPI multiplied by [1024](https://docs.gtk.org/gtk4/property.Settings.gtk-xft-dpi.html).
> - Fonts with your [real](https://dpi.lv/) DPI (like *94\*1024*) might look better than with artificial (like *96\*1024*) one, but you may encounter glitches (e.g. no borders on pop-up tips) in your application.
> - Although *X resources* and *xsettings* parameter names may look similar, they all are case-sensitive. E.g. you should put `Xft.dpi: 96` in `~/.Xresources` and `Xft/DPI  98304` in `~/.xsettingsd.conf`.

## Usage

[Start](Help/Reading.md#control-of-systemd-units) the [user unit](Systemd/User.md) `xsettingsd.service`.

This unit is *static,* so it cannot be [enabled](Help/Reading.md#control-of-systemd-units) directly. You can autostart it (or `xsettingsd` binary) on [Xorg](Autostarting.md#on-xorg-startup), [desktop environment](Autostarting.md#on-desktop-environment-startup) or [window manager](Autostarting.md#on-window-manager-startup) startup.

> **Note:** [KDE](KDE.md) with [kde-gtk-config](https://archlinux.org/packages/?name=kde-gtk-config) installed will start the [binary](https://github.com/KDE/kde-gtk-config/blob/f14f9014b7245c8321848d75801a5e1a5582fd48/kded/config_editor/xsettings.cpp#L70) automatically.

The unit is configured as `PartOf` the `graphical-session.target`, so it stops (restarts) when `graphical-session.target` is stopped (restarted), see [systemd.unit(5) § \[UNIT\] SECTION OPTIONS](https://man.archlinux.org/man/systemd.unit.5#%5BUNIT%5D_SECTION_OPTIONS) and [systemd.special(7) § Special Passive User Units](https://man.archlinux.org/man/systemd.special.7#Special_Passive_User_Units).

## Troubleshooting

### Unable to open connection to X server

Check that `DISPLAY` and `XAUTHORITY` environment variables are set.

If you are starting the [systemd](Systemd.md) unit, check that `systemctl --user import-environment DISPLAY XAUTHORITY` was executed (it can be done by `/etc/X11/xinit/xinitrc.d/50-systemd-user.sh` invoked from your `~/.xinitrc`).
