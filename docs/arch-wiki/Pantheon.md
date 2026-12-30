---
title: "Pantheon"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Pantheon"
license: "GFDL-1.3-or-later"
categories: ["Desktop environments"]
revision: 883745
updated: "2026-08-21"
---

# Pantheon

**Related articles**

- [Desktop environment](Desktop_environment.md)

[Pantheon](https://en.wikipedia.org/wiki/Elementary_OS#Pantheon_desktop_environment) is the desktop environment of [elementary OS](https://elementary.io/). It is written in [Vala](https://en.wikipedia.org/wiki/Vala_%28programming_language%29), using [GTK 3](GTK.md) and [Granite](https://github.com/elementary/granite).

## Development

[elementary OS](https://elementary.io/) releases are derived from [Ubuntu's](https://wiki.archlinux.org/title/Arch_compared_to_other_distributions#Ubuntu) LTS releases, typically trailing Ubuntu's cycle by a few weeks or months. However, its constituent packages are updated continuously. See the official [github repository](https://github.com/elementary) and consult their [community slack](https://elementarycommunity.slack.com/).

## Installation

### Package sources

#### Official repository

The Pantheon desktop environment and elementary OS's curated applications are provided by the [pantheon](https://archlinux.org/groups/x86_64/pantheon/) group.

#### Unofficial repository

[extra-alucryd](https://wiki.archlinux.org/title/Unofficial_user_repositories#alucryd) contains [a few packages](https://github.com/alucryd/aur-alucryd/tree/master/pantheon) not yet available in the [pantheon](https://archlinux.org/groups/x86_64/pantheon/) group.

#### AUR

[PKGBUILDs](https://wiki.archlinux.org/title/PKGBUILD) for many Pantheon-related packages, such as third-party applications developed for elementary OS and unstable development packages, are available in the [AUR](https://wiki.archlinux.org/title/Arch_User_Repository).

> **Warning:** Do not install AUR packages indiscriminately.

### Desktop environment

For the minimal Pantheon shell, install [pantheon-session](https://archlinux.org/packages/?name=pantheon-session), which pulls several dependencies and core components:

- [gala](https://archlinux.org/packages/?name=gala): Window and compositing manager
- [wingpanel](https://archlinux.org/packages/?name=wingpanel): Top panel for application launcher, clock, and indicators
- [pantheon-applications-menu](https://archlinux.org/packages/?name=pantheon-applications-menu): Application launcher formerly known as "Slingshot"
- [plank](https://archlinux.org/packages/?name=plank): macOS-style Dock

### Services

These optional packages provide (background) services for Pantheon and elementary OS applications:

- [pantheon-geoclue2-agent](https://archlinux.org/packages/?name=pantheon-geoclue2-agent): Geoclue2 authentication agent
- [pantheon-polkit-agent](https://archlinux.org/packages/?name=pantheon-polkit-agent): Polkit authentication agent
- [pantheon-print](https://archlinux.org/packages/?name=pantheon-print): Print settings dialog
- [pantheon-settings-daemon](https://archlinux.org/packages/?name=pantheon-settings-daemon): Supplemental settings daemon

### Theme and configuration

These optional packages contribute to the look and feel of the desktop:

- [lightdm-pantheon-greeter](https://archlinux.org/packages/?name=lightdm-pantheon-greeter): LightDM greeter
- [pantheon-default-settings](https://archlinux.org/packages/?name=pantheon-default-settings): Default appearance, behavior, and configuration.

> **Note:** Contains settings for theme packages and fonts to be installed separately:
> - [elementary-icon-theme](https://archlinux.org/packages/?name=elementary-icon-theme): Vector icon theme from which elementary originated
> - [elementary-wallpapers](https://archlinux.org/packages/?name=elementary-wallpapers): elementary OS wallpaper collection
> - [gtk-theme-elementary](https://archlinux.org/packages/?name=gtk-theme-elementary): elementary OS stylesheet
> - [ttf-droid](https://archlinux.org/packages/?name=ttf-droid): General-purpose fonts from Google's Android
> - [ttf-opensans](https://archlinux.org/packages/?name=ttf-opensans): Sans-serif fonts from Google
> - [ttf-roboto](https://archlinux.org/packages/?name=ttf-roboto): Google’s signature family of fonts
> - [sound-theme-elementary](https://archlinux.org/packages/?name=sound-theme-elementary): A set of system sounds

- [switchboard](https://archlinux.org/packages/?name=switchboard): Pluggable settings manager similar to [gnome-control-center](https://archlinux.org/packages/?name=gnome-control-center)

### Applications

These are some of the original, patched, and selected packages that comprise the optional elementary OS software suite:

- [capnet-assist](https://archlinux.org/packages/?name=capnet-assist): Easily log into public WiFi networks
- [epiphany](https://archlinux.org/packages/?name=epiphany): Web browser
- [pantheon-calculator](https://archlinux.org/packages/?name=pantheon-calculator): Calculator
- [pantheon-camera](https://archlinux.org/packages/?name=pantheon-camera): Webcam app formerly known as "Snap"
- [pantheon-code](https://archlinux.org/packages/?name=pantheon-code): Text editor formerly known as "Scratch"
- [pantheon-files](https://archlinux.org/packages/?name=pantheon-files): File explorer developed from Marlin
- [pantheon-music](https://archlinux.org/packages/?name=pantheon-music): Audio player formerly known as "Noise"
- [pantheon-photos](https://archlinux.org/packages/?name=pantheon-photos): Photo manager developed from Shotwell
- [pantheon-screencast](https://aur.archlinux.org/packages/pantheon-screencast/) (AUR): Simple screencaster forked from Eidete
- [pantheon-screenshot](https://archlinux.org/packages/?name=pantheon-screenshot): Screenshot utility
- [pantheon-shortcut-overlay](https://archlinux.org/packages/?name=pantheon-shortcut-overlay): OS-wide shortcut overlay
- [pantheon-terminal](https://archlinux.org/packages/?name=pantheon-terminal): Terminal emulator
- [pantheon-videos](https://archlinux.org/packages/?name=pantheon-videos): Video player formerly known as "Audience" (GStreamer backend)
- [simple-scan](https://archlinux.org/packages/?name=simple-scan): Simple scan utility

## Launching Pantheon

### Via display manager

[pantheon-session](https://archlinux.org/packages/?name=pantheon-session) provides a [gnome-session](https://archlinux.org/packages/?name=gnome-session) entry for display managers, such as [LightDM](LightDM.md).

#### Autostart applications with a display manager

- Use [XDG Autostarts](GNOME.md#autostart).
- Use [systemd units](Systemd.md#using-units).

### Via xinit

Use [xinitrc](Xinit.md#xinitrc) to launch the Pantheon shell components by [appending](Help/Reading.md#append-add-create-edit) them at the end of the file, ie:

`~/.xinitrc`
```
...
io.elementary.wingpanel &
plank &
exec gala
```

#### Autostart applications with xinit

- Run something just once, when X starts, by adding it to [xinitrc](Xinit.md#xinitrc) before the `exec gala` line.
- Use [systemd units](Systemd.md#using-units).
- Use [XDG Autostarts](XDG_Autostart.md) via [dapper](https://aur.archlinux.org/packages/dapper/) (AUR), [dex-git](https://aur.archlinux.org/packages/dex-git/) (AUR), or [fbautostart](https://aur.archlinux.org/packages/fbautostart/) (AUR).

## Configuration and workarounds

Configure Pantheon via [switchboard](https://archlinux.org/packages/?name=switchboard) and its plugs, which must be installed separately.

Pantheon components, except for [plank](Plank.md), store their configuration in the `org.pantheon` or `io.elementary` [dconf keys](GNOME.md#configuration).

> **Note:** [switchboard-plug-pantheon-tweaks-git](https://aur.archlinux.org/packages/switchboard-plug-pantheon-tweaks-git/) (AUR) provides easy access to [customizations for various aspects of the Pantheon desktop and applications](https://raw.githubusercontent.com/elementary-tweaks/elementary-tweaks/master/docs/screenshot.png), similar to [gnome-tweaks](https://archlinux.org/packages/?name=gnome-tweaks).

### General

#### Missing D-Bus services

Pantheon components and elementary OS software are increasingly delegating certain functions to the [gala](https://archlinux.org/packages/?name=gala) window manager, in preparation for the transition to [Wayland](Wayland.md). If you are using another window manager with Pantheon components or elementary OS software, you may see errors like the following:

```
** (io.elementary.screenshot:10150): ERROR **: 15:17:28.099: ScreenshotBackend.vala:37: Couldn't get dbus proxy: GDBus.Error:org.freedesktop.DBus.Error.ServiceUnknown: The name org.gnome.Shell.Screenshot was not provided by any .service files
```

In this situation, you have a few options:

1. Downgrade to a version of the software prior to when this dbus request was implemented.
2. Use the [gala](https://archlinux.org/packages/?name=gala) window manager.
3. Implement the missing interfaces on your own.
4. Find a different software for the functionality you are seeking (e.g. a different screenshot tool)

#### "No such key" when installing packages

Several dconf keys [pantheon-default-settings](https://archlinux.org/packages/?name=pantheon-default-settings) expects are missing, as it is written for an older version of [gnome-settings-daemon](https://archlinux.org/packages/?name=gnome-settings-daemon). This is not a problem, but if the messages are an annoyance, comment out or remove the specified keys from `/usr/share/glib-2.0/schemas/25_pantheon-default-settings.gschema.override`.

### Desktop

#### Crashes at login

##### "Oh no! Something has gone wrong."

One of the `RequiredComponents` in Pantheon's session file may be failing.

This may be worked around by removing the failed component from `/usr/share/gnome-session/sessions/pantheon.session`.

> **Tip:** Most often, the culprit is one or more of the [gnome-settings-daemon](https://archlinux.org/packages/?name=gnome-settings-daemon) services.

##### Returns to display manager

See [gnome-session crashes on session startup](GNOME/Troubleshooting.md#gnome-shell--gnome-session-crashes-on-session-startup).

> **Tip:** Most of the time, waiting a little longer to log in is sufficent to clear whatever blockage the previous session has left behind.

#### Incorrect screen resolutions with multiple monitors

[lightdm-pantheon-greeter](https://archlinux.org/packages/?name=lightdm-pantheon-greeter) attempts to setup monitors from `monitors.xml`, instead of Xorg configuration, which [does not seem to work reliably](https://bbs.archlinux.org/viewtopic.php?pid=1928724#p1928724).

An alternative is to use another greeter, such as [lightdm-gtk-greeter](https://archlinux.org/packages/?name=lightdm-gtk-greeter).

#### Touchpad gestures

Install [touchegg](https://archlinux.org/packages/?name=touchegg). However, this package comes with some gestures that could conflict with pantheon's gestures. You can copy `/usr/share/touchegg/touchegg.conf` to `~/.local/share/touchegg/` and delete these gesture settings. For more instructions, refer to [Touchegg](Touchegg.md).

#### Change wallpaper and text scaling

Install [switchboard-plug-desktop](https://archlinux.org/packages/?name=switchboard-plug-desktop) and configure in switchboard.

### Files

### Plank

See [Plank](Plank.md).

#### Not launching at startup

Since cerbere was retired, [pantheon-session](https://archlinux.org/packages/?name=pantheon-session) expects plank to use [this xdg autostart](https://github.com/elementary/dock/blob/master/data/autostart.desktop) to initiate and request gnome-session's built in management to maintain it.

> **Note:** `X-GNOME-Autostart-Phase=Panel` should be commented out to avoid stalls on startup.

Either install [pantheon-dock-git](https://aur.archlinux.org/packages/pantheon-dock-git/) (AUR), or create `/etc/xdg/autostart/plank.desktop`.

### Terminal

#### Opacity

Set the dconf key `io.elementary.terminal.settings.background` to your desired background color and opacity with an RGBA value, ie the default: `rgba(46, 46, 46, 0.95)`.

### Wingpanel

#### Indicators

Wingpanel does not come with any indicators; they must be installed separately.

At the minimum, you will probably want to install:

- [pantheon-applications-menu](https://archlinux.org/packages/?name=pantheon-applications-menu): Applications menu and "Run" dialog
- [wingpanel-indicator-datetime](https://archlinux.org/packages/?name=wingpanel-indicator-datetime): Clock and calendar widget

##### Third-party indicators

When launched [#Via display manager](Pantheon.md#via-display-manager), if third-party indicators' [XDG Autostarts](XDG_Autostart.md) contain `OnlyShowIn=`, append `Pantheon;` to it.

##### Session indicator menus unresponsive

- The *Lock* menu item requires a *Lock* dbus method provided by an `org.gnome.ScreenSaver` dbus service.
- The *Shutdown...* and *Log Out..* menu items request dialogs which require the [gala](https://archlinux.org/packages/?name=gala) window manager to appear. If you intend to use any other window manager, an alternative is required—such as [wingpanel-indicator-session-git](https://aur.archlinux.org/packages/wingpanel-indicator-session-git/) (AUR).

#### Dynamic transparency

The [gala](https://archlinux.org/packages/?name=gala) window manager provides Wingpanel with dynamic transparency.

With [gtk-theme-elementary](https://archlinux.org/packages/?name=gtk-theme-elementary), it becomes opaque when a maximized window occupies the screen and otherwise blends with the wallpaper; using other GTK themes may produce a statically opaque panel.

To achieve the behavior within another theme, add the following code to its css or the override file, `~/.config/gtk-3.0/gtk.css`:

```
/*********************
 * wingpanel support *
 ********************/

.panel {
    background-color: transparent;
    transition: all 1s ease-in-out;
}

.panel.maximized {
    background-color: #000;
}
```
