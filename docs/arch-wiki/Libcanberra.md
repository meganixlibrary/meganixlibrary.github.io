---
title: "Libcanberra"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Libcanberra"
license: "GFDL-1.3-or-later"
categories: ["Development"]
revision: 852156
updated: "2025-11-08"
---

# Libcanberra

**Related articles**

- [GTK](GTK.md)
- [Desktop notifications](Desktop_notifications.md)

**Libcanberra** is a simple abstract interface for playing event sounds. It implements the [XDG Sound Theme and Naming Specifications](https://freedesktop.org/wiki/Specifications/sound-theme-spec/) for generating event sounds on free desktops, such as GNOME. Further description [here](http://0pointer.de/lennart/projects/libcanberra/)

## Installation

Libcanberra can be installed with the package [libcanberra](https://archlinux.org/packages/?name=libcanberra). libcanberra no longer requires any backends for ALSA, pulseaudio or gstreamer, as they are now built in to the [libcanberra](https://archlinux.org/packages/?name=libcanberra) package.

It is necessary to have a sound theme installed in order to hear any event sound:

- The default sound theme 'freedesktop' ([sound-theme-freedesktop](https://archlinux.org/packages/?name=sound-theme-freedesktop)) will be installed as dependency of libcanberra.
- Alternatively, search for "sound-theme" in the [official repositories](https://wiki.archlinux.org/title/Official_repositories) or the [Arch User Repository](https://wiki.archlinux.org/title/Arch_User_Repository).

## Configuration

By default, the GTK module is loaded automatically when a GTK application launched. You can overwrite the default settings in the user's GtkSettings file:

`$HOME/.gtkrc-2.0 and $XDG_CONFIG_HOME/gtk-3.0/settings.ini`
```
gtk-enable-event-sounds=true
gtk-enable-input-feedback-sounds=true
gtk-sound-theme-name=freedesktop
```

In GNOME, these settings are managed by gnome-settings-daemon, and the configuration is available in GSettings under the `org.gnome.desktop.sound` schema.

## systemd

To enable bootup, shutdown and reboot sounds using canberra, [enable](Help/Reading.md#control-of-systemd-units) `canberra-system-bootup.service`.

## See also

- [Libcanberra Reference Manual](http://0pointer.de/lennart/projects/libcanberra/gtkdoc/)
