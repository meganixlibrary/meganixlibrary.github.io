---
title: "Autostarting"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Autostarting"
license: "GFDL-1.3-or-later"
aliases: ["Autostart", "Startup file"]
categories: ["System administration"]
revision: 882811
updated: "2026-08-06"
---

# Autostarting

This article links to various methods to launch scripts or applications automatically when some particular event is taking place.

## On bootup / shutdown

[Enable](Help/Reading.md#control-of-systemd-units) the relevant [systemd](Systemd.md) services. If an application does not provide a systemd service, [write](Systemd.md#writing-unit-files) your own.

## On user login / logout

[Enable](Help/Reading.md#control-of-systemd-units) the relevant [user unit](Systemd/User.md).

## On device plug in / unplug

Use [udev](Udev.md) rules.

## On time events

Periodically at certain times, dates or intervals:

- [systemd/Timers](Systemd/Timers.md)
- [Cron](Cron.md)

Once at a date and time:

- [systemd/Timers](Systemd/Timers.md)
- [at](https://archlinux.org/packages/?name=at)

## On filesystem events

Use an [inotify](https://en.wikipedia.org/wiki/inotify) event watcher:

- [inotify-tools](https://archlinux.org/packages/?name=inotify-tools), see [inotifywait(1)](https://man.archlinux.org/man/inotifywait.1)
- [incron](Incron.md)
- [fswatch](https://archlinux.org/packages/?name=fswatch)
- [entr](https://archlinux.org/packages/?name=entr)
- [systemd](Systemd.md) can activate units on filesystem events using [systemd.path(5)](https://man.archlinux.org/man/systemd.path.5) files

## On shell login / logout

See [Command-line shell#Configuration files](Command-line_shell.md#configuration-files).

## On Xorg startup

- [xinitrc](Xinit.md#xinitrc) if you are starting [Xorg](Xorg.md) manually with [xinit](Xinit.md).
- [xprofile](Xprofile.md) if you are using a [display manager](Display_manager.md).

## On desktop environment startup

Most [desktop environments](Desktop_environment.md) implement [XDG Autostart](XDG_Autostart.md).

If the desktop environments has an article, see its *Autostart* section.

- [GNOME#Autostart](GNOME.md#autostart)
- [KDE#Autostart](KDE/configuration.md#autostart)
- [Xfce#Autostart](Xfce.md#autostart)
- [LXDE#Autostart](LXDE.md#autostart)
- [LXQt#Autostart](LXQt.md#autostart)

## On window manager startup

Many [window managers](Window_manager.md) (and [Wayland compositors](https://wiki.archlinux.org/title/Wayland_compositor)) implement [XDG Autostart](XDG_Autostart.md).

If it has an article, see its *Autostart* section.

- [awesome#Autostart](Awesome.md#autostart)
- [dwm#Autostart](Dwm.md#autostart)
- [Fluxbox#Autostart](Fluxbox.md#autostart)
- [FVWM#Autostart](FVWM.md#autostart)
- [Hyprland#Autostart](Hyprland.md#autostart)
- [i3#Autostart](I3.md#autostart)
- [IceWM#Autostart](IceWM.md#autostart)
- [JWM#Autostart](JWM.md#autostart)
- [Labwc#Autostart](Labwc.md#autostart)
- [Niri#Autostart](Niri.md#autostart)
- [Openbox#Autostart](Openbox.md#autostart)
- [PekWM#Autostart](PekWM.md#autostart)
- [Qtile#Autostart](Qtile.md#autostart)
- [Ratpoison#Autostart](Ratpoison.md#autostart)
- [River#Autostart](River.md#autostart)
- [Sway#Autostart](Sway.md#autostart)
