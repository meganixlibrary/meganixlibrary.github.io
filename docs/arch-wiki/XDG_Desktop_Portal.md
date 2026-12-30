---
title: "XDG Desktop Portal"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/XDG_Desktop_Portal"
license: "GFDL-1.3-or-later"
aliases: ["Xdg-desktop-portal"]
categories: ["Freedesktop.org"]
revision: 888319
updated: "2026-10-19"
---

# XDG Desktop Portal

**Related articles**

- [Flatpak](Flatpak.md)
- [PipeWire#WebRTC screen sharing](PipeWire.md#webrtc-screen-sharing)

From the [Flatpak documentation](https://docs.flatpak.org/en/latest/desktop-integration.html#portals):

Portals are the framework for securely accessing resources from outside an application sandbox. They provide a range of common features to applications, including: determining network status, opening a file with a file chooser, opening URIs, taking screenshots and screencasts \[...\]

Portals were designed for use with applications sandboxed through [Flatpak](Flatpak.md), but any application can use portals to provide uniform access to features independent of desktops and toolkits. This is commonly used, for example, to [allow screen sharing](PipeWire.md#webrtc-screen-sharing) on [Wayland](Wayland.md) via [PipeWire](PipeWire.md), or to [use file open and save dialogs](Firefox/configuration.md#kde-integration) on [Firefox](Firefox.md) that use the same toolkit as your current [desktop environment](Desktop_environment.md).

## Installation

[Install](Help/Reading.md#installation-of-packages) [xdg-desktop-portal](https://archlinux.org/packages/?name=xdg-desktop-portal) and one or more [backends](XDG_Desktop_Portal.md#backends). The package includes a [systemd/User](Systemd/User.md) service that will be automatically started via [D-Bus](D-Bus.md).

## Backends

When an application sends a request to the portal, it is handled by `xdg-desktop-portal`, which then forwards it to a backend implementation. This allows implementations to provide suitable user interfaces that fit into the user's desktop environments, and access environment-specific APIs for requests like opening a URI or recording the screen. Multiple backends can be installed and used at the same time. For example, a [Sway](Sway.md) setup may use [xdg-desktop-portal-wlr](https://archlinux.org/packages/?name=xdg-desktop-portal-wlr) for screen sharing support and [xdg-desktop-portal-gtk](https://archlinux.org/packages/?name=xdg-desktop-portal-gtk) as a fallback for all other interfaces that *xdg-desktop-portal-wlr* does not implement.

Portal backend definitions are located in `/usr/share/xdg-desktop-portal/portals/*.portal`. Each portal backend file contains a list of interfaces that it can handle, and the desktop environments which it supports.

### List of backends and interfaces

The following table lists all backends available and their support for certain common interfaces.

| Backend | Supported environment | Toolkit | Access portal | Account portal | App chooser portal | Background portal | Clipboard portal | Dynamic launcher portal | Email portal | File chooser portal | Global shortcuts portal | Inhibit portal | Input capture portal | Notification portal | Print portal | Remote desktop portal | Screen cast portal | Screenshot portal | Secret portal | Settings portal | Wallpaper portal |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [xdg-desktop-portal-cosmic](https://archlinux.org/packages/?name=xdg-desktop-portal-cosmic) | [COSMIC](COSMIC.md) | iced | Yes | No | No | No | No | No | No | Yes | No | No | No | No | No | No | Yes | Yes | No | Yes | No |
| [xdg-desktop-portal-dde](https://archlinux.org/packages/?name=xdg-desktop-portal-dde) | [Deepin](Deepin_Desktop_Environment.md) | [Qt](Qt.md) 6 | Yes | Yes | Yes | Yes | No | No | No | Yes | Yes | Yes | No | Yes | No | No | No | Yes | Yes | Yes | Yes |
| [xdg-desktop-portal-gnome](https://archlinux.org/packages/?name=xdg-desktop-portal-gnome) | [GNOME](GNOME.md) | [GTK](GTK.md) 4 | Yes | Yes | Yes | Yes | Yes | Yes | No | Yes | Yes | No | Yes | Yes | Yes | Yes | Yes | Yes | No | Yes | Yes |
| [xdg-desktop-portal-gtk](https://archlinux.org/packages/?name=xdg-desktop-portal-gtk) | *generic* | [GTK](GTK.md) 3 | Yes | Yes | Yes | No | No | Yes | Yes | Yes | No | Yes | No | Yes | Yes | No | No | No | No | Yes | No |
| [xdg-desktop-portal-gtk4-git](https://aur.archlinux.org/packages/xdg-desktop-portal-gtk4-git/) (AUR) | *generic* | [GTK](GTK.md) 4 | Yes | Yes | Yes | No | Yes | Yes | Yes | Yes | No | Yes | No | Yes | Yes | No | No | No | No | Yes | No |
| [xdg-desktop-portal-hyprland](https://archlinux.org/packages/?name=xdg-desktop-portal-hyprland) | [Hyprland](Hyprland.md)¹ | [Qt](Qt.md) 6 | No | No | No | No | No | No | No | No | Yes | No | Yes | No | No | No | Yes | Yes | No | No | No |
| [xdg-desktop-portal-kde](https://archlinux.org/packages/?name=xdg-desktop-portal-kde) | [KDE Plasma](KDE/installation.md#plasma) | [Qt](Qt.md) 6 | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | No | Yes | Yes |
| [xdg-desktop-portal-luminous](https://aur.archlinux.org/packages/xdg-desktop-portal-luminous/) (AUR) | wlroots | iced | Yes | No | No | Yes | Yes | No | No | No | No | No | Yes | No | No | Yes | Yes | Yes | No | Yes | No |
| [xdg-desktop-portal-lxqt](https://archlinux.org/packages/?name=xdg-desktop-portal-lxqt) | [LXQt](LXQt.md) | [Qt](Qt.md) 6 | Yes | No | No | No | No | No | No | Yes | No | No | No | No | No | No | No | No | No | No | No |
| [xdg-desktop-portal-phosh](https://archlinux.org/packages/?name=xdg-desktop-portal-phosh) | Phosh | [GTK](GTK.md) 4 | No | Yes | Yes | No | No | No | No | Yes | No | No | No | Yes | No | No | No | No | No | Yes | Yes |
| [xdg-desktop-portal-td](https://aur.archlinux.org/packages/xdg-desktop-portal-td/) (AUR) | theDesk | [Qt](Qt.md) 6 | Yes | Yes | No | No | No | No | No | Yes | No | No | No | Yes | No | No | No | Yes | No | Yes | No |
| [xdg-desktop-portal-wlr](https://archlinux.org/packages/?name=xdg-desktop-portal-wlr) | wlroots | – | No | No | No | No | No | No | No | No | No | No | No | No | No | No | Yes | Yes | No | No | No |
| [xdg-desktop-portal-xapp](https://archlinux.org/packages/?name=xdg-desktop-portal-xapp) | [Cinnamon](Cinnamon.md)² | – | No | No | No | Yes | No | No | No | No | No | Yes | No | No | No | No | No | Yes | No | Yes | Yes |

1. Works with all wlroots-based compositors, but provides extra functionality when used with [Hyprland](Hyprland.md) such as sharing individual windows.
2. Provides partial support also for [MATE](MATE.md) and [Xfce](Xfce.md).

The following packages provide a specific backend only, and not specific to a desktop environment:

- [darkman](https://archlinux.org/packages/?name=darkman) implements the Settings portal backend (only for color scheme setting).
- [gnome-keyring](https://archlinux.org/packages/?name=gnome-keyring) implements the Secret portal backend.
- [kwallet](https://archlinux.org/packages/?name=kwallet) implements the Secret portal backend.
- [pikeru](https://aur.archlinux.org/packages/pikeru/) (AUR) implements the File chooser portal backend with its own GUI application.
- [portty-git](https://aur.archlinux.org/packages/portty-git/) (AUR) implements the File chooser portal backend. It can spawn interactive terminal sessions with shell shims for selecting files using any command-line tools. Also supports headless mode for controlling dialogs from existing terminals without spawning new windows, and queue mode for pre-selecting files before applications even request the dialog.
- [xdg-desktop-portal-shana](https://aur.archlinux.org/packages/xdg-desktop-portal-shana/) (AUR) implements the File chooser portal backend. It redirects requests to GNOME/GTK/KDE/LXQt backends.
- [xdg-desktop-portal-termfilechooser-git](https://aur.archlinux.org/packages/xdg-desktop-portal-termfilechooser-git/) (AUR) implements the File chooser portal backend. It allows using a [terminal file manager](List_of_applications/Utilities/files.md#console) as a file chooser.
- [xdg-desktop-portal-termfilechooser-hunkyburrito-git](https://aur.archlinux.org/packages/xdg-desktop-portal-termfilechooser-hunkyburrito-git/) (AUR) is a new fork for the now archived xdg-desktop-portal-termfilechooser-git that implements the File chooser portal backend and allows using a [terminal file manager](List_of_applications/Utilities/files.md#console) as a file chooser.

## Configuration

When a request is made, `xdg-desktop-portal` will use the `/usr/share/xdg-desktop-portal/DE-portals.conf` file, where *DE* is based on the `XDG_CURRENT_DESKTOP` [environment variable](Environment_variables.md). These files are provided by the desktop environments themselves and determine which backends should be used when a specific environment is running.

If you want to override the desktop environment defaults, or your desktop environment does not provide a default configuration, you may create a portal configuration file at `$XDG_CONFIG_HOME/xdg-desktop-portal/portals.conf` to determine which backends you want to use, either generally or for each individual interface. If you use multiple desktop environments, you may also create multiple `$XDG_CONFIG_HOME/xdg-desktop-portal/DE-portals.conf` files for each environment.

For example, if your desktop environment does not have a portal backend, and you want to use [xdg-desktop-portal-gtk](https://archlinux.org/packages/?name=xdg-desktop-portal-gtk) as a generic fallback but also use the LXQt file picker through [xdg-desktop-portal-lxqt](https://archlinux.org/packages/?name=xdg-desktop-portal-lxqt), you can use the following configuration:

`~/.config/xdg-desktop-portal/portals.conf`
```
[preferred]
default=gtk
org.freedesktop.impl.portal.FileChooser=lxqt
```

See [portals.conf(5)](https://man.archlinux.org/man/portals.conf.5) for more information.

### Force desktop environment

In some cases, such as when you have a standalone [window manager](Window_manager.md), you might want to make `xdg-desktop-portal` to think you are using a specific desktop environment. This can be achieved by setting the [XDG_CURRENT_DESKTOP](Environment_variables.md#examples) environment variable for the `xdg-desktop-portal.service` [user unit](Systemd/User.md) using a [drop-in snippet](Systemd.md#drop-in-files). For example, to use the backend associated with KDE:

`~/.config/systemd/user/xdg-desktop-portal.service.d/override.conf`
```
[Service]
Environment="XDG_CURRENT_DESKTOP=KDE"
```

### xdg-desktop-portal-wlr

This portal's functionality (mainly, screencasting selection) can be configured, see [xdg-desktop-portal-wlr(5)](https://man.archlinux.org/man/xdg-desktop-portal-wlr.5). Per-user configuration is read by default from the file at `~/.config/xdg-desktop-portal-wlr/$XDG_CURRENT_DESKTOP` (specific compositor), else `~/.config/xdg-desktop-portal-wlr/config`.

## Troubleshooting

### Portal does not start

For [xdg-desktop-portal-wlr](https://archlinux.org/packages/?name=xdg-desktop-portal-wlr) and [xdg-desktop-portal-hyprland](https://archlinux.org/packages/?name=xdg-desktop-portal-hyprland) to work, the `XDG_CURRENT_DESKTOP` and `WAYLAND_DISPLAY` environment variables have to be set in the [systemd user session](Systemd/User.md#environment-variables).

`XDG_CURRENT_DESKTOP` has to be set to the name of your compositor, e.g. `XDG_CURRENT_DESKTOP=sway`. `WAYLAND_DISPLAY` is set automatically by the compositor.

Check whether these variables are set with `systemctl --user show-environment`. If they are not set, import these environment variables into the systemd user session and dbus by running the following commands before launching the compositor (e.g., include them in the compositor's configuration file).

```
$ systemctl --user import-environment WAYLAND_DISPLAY XDG_CURRENT_DESKTOP
$ dbus-update-activation-environment --systemd WAYLAND_DISPLAY XDG_CURRENT_DESKTOP=compositor_name
```

> **Note:** These environment variables needs to be set before the compositor starts. This is usually done through the compositor's own configuration, see its documentation for details.

> **Tip:**
> - [Sway](Sway.md) provides a drop-in file which does this automatically, see [Sway#Configuration](Sway.md#configuration).
> - [Hyprland](Hyprland.md) may not automatically set these environment variables. You can specify them manually, see [Hyprland Wiki](https://wiki.hyprland.org/Configuring/Environment-variables/#xdg-specifications).

See [\[1\]](https://github.com/emersion/xdg-desktop-portal-wlr#running) and [\[2\]](https://github.com/emersion/xdg-desktop-portal-wlr/wiki) for more details.

If the window manager has been launched via TTY, or greetd, that does not set the graphical-session.target, there is a workaround to edit xdg-desktop-portal.service and comment out:

`/usr/lib/systemd/user/xdg-desktop-portal.service`
```
[Unit]
Description=Portal service
# PartOf=graphical-session.target
# Requisite=graphical-session.target
# After=graphical-session.target

[Service]
Type=dbus
BusName=org.freedesktop.portal.Desktop
ExecStart=/usr/lib/xdg-desktop-portal
Slice=session.slice
```

### Sharing one of several monitors/windows with xdg-desktop-portal-wlr

`xdg-desktop-portal-wlr` requires an external chooser to select the shared monitor. By default, it looks for [slurp](https://archlinux.org/packages/?name=slurp), [wmenu](https://archlinux.org/packages/?name=wmenu), [wofi](https://archlinux.org/packages/?name=wofi), [rofi](https://archlinux.org/packages/?name=rofi), [bemenu](https://archlinux.org/packages/?name=bemenu), [mew](https://aur.archlinux.org/packages/mew/) (AUR), and [fuzzel](https://archlinux.org/packages/?name=fuzzel), in this order. When using *slurp*, after a request for screen sharing you will be presented with a crosshair cursor and you will need to click the screen you want to share. When using *wmenu*, *wofi* or *bemenu*, you will be presented with a menu of available displays and windows to share. If no choosers are available, `xdg-desktop-portal-wlr` will fallback to the first monitor found. For more information, see [xdg-desktop-portal-wlr(5) § SCREENCAST OPTIONS](https://man.archlinux.org/man/xdg-desktop-portal-wlr.5#SCREENCAST_OPTIONS).

### Poor font rendering in GTK applications on KDE Plasma

Some GTK apps require [xdg-desktop-portal-gtk](https://archlinux.org/packages/?name=xdg-desktop-portal-gtk) on Plasma in order to render font correctly. Install it and then run:

```
$ /usr/lib/xdg-desktop-portal --replace
```

### GTK (possibly others) file chooser not working

If the application runs on X11 via [Xwayland](Wayland.md#xwayland) (see [Wayland#Detect Xwayland applications](Wayland.md#detect-xwayland-applications)), then `xdg-desktop-portal-gtk` will show up on demand, but after you select the file nothing will happen. In that case adding `DISPLAY=:0` to the `xdg-desktop-portal-gtk` environment might help. To do this, you can either follow the instructions above about `import-environment` or just [edit](Systemd.md#editing-provided-units) the systemd user unit file of `xdg-desktop-portal-gtk`. Alternatively, you can force the application to use [Wayland](Wayland.md) (e.g. if it is using [Electron](Wayland.md#electron)).

### xdg-desktop-portal-kde responds with wrong color scheme

The KDE desktop portal determines whether the user prefers a light or dark appearance by checking the brightness of the current [Qt](Qt.md) theme's background color. [\[3\]](https://invent.kde.org/plasma/xdg-desktop-portal-kde/-/blob/94e51ca80213ec4d69b5dbd351765007cf73f80a/src/settings.cpp#L258)

Since [xdg-desktop-portal-kde](https://archlinux.org/packages/?name=xdg-desktop-portal-kde) is commonly started by systemd through D-Bus, it does not inherit environment variables set only in the user's login or interactive shell, such as `QT_QPA_PLATFORMTHEME`. In environments other than KDE Plasma or GNOME, Qt may also fall back to its default configuration rather than the theme configured for the user's desktop environment. See [Qt#Configuration of Qt 5/6 applications under environments other than KDE Plasma](Qt.md#configuration-of-qt-56-applications-under-environments-other-than-kde-plasma).

If you rely on `QT_QPA_PLATFORMTHEME` to configure the appearance of Qt applications, set it in the systemd user instance as well. For example with:

`~/.config/environment.d/envvars.conf`
```
QT_QPA_PLATFORMTHEME=kde
```

The variable must be present in the systemd user instance before [xdg-desktop-portal-kde](https://archlinux.org/packages/?name=xdg-desktop-portal-kde) is started. See [systemd/User#Environment variables](Systemd/User.md#environment-variables) for details.

## See also

- [Project homepage](https://flatpak.github.io/xdg-desktop-portal/)
- [Portal Documentation](https://flatpak.github.io/xdg-desktop-portal/docs/): Lists all APIs applications and backends can implement.
