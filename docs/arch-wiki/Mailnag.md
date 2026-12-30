---
title: "Mailnag"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Mailnag"
license: "GFDL-1.3-or-later"
categories: ["Applications"]
revision: 875970
updated: "2026-05-21"
---

# Mailnag

mailnag is a Wayland e-mail notification daemon. It integrates well with [mako](https://archlinux.org/packages/?name=mako) and [libnotify](https://archlinux.org/packages/?name=libnotify) and comes with interactive configuration tooling, making setup very straight-forward.

## Installation

*mailnag* can be [installed](Help/Reading.md#installation-of-packages) with the [mailnag](https://archlinux.org/packages/?name=mailnag) package.

> **Note:** You may also want to install [gnome-keyring](https://archlinux.org/packages/?name=gnome-keyring) to satisfy the needed `org.freedesktop.secrets` service file.

> **Warning:** Mailnag is currently unmaintained, and won't work with modern versions of Python out of the box.

## Configuration

Run `mailnag-config` to create an initial configuration at `~/.config/mailnag/mailnag.cfg`.

## Usage

Users can run *mailnag* from within a shell while running a [Wayland](Wayland.md) or [Xorg](Xorg.md) session, given that a notification daemon is running.

> **Note:** *mailnag* needs to be able to access a valid [dbus](D-Bus.md) session to communicate with a notification back-end.

## Autostart

*mailnag* supports [XDG Autostart](XDG_Autostart.md) out of the box. A [systemd user service](Systemd/User.md) example has been included below as another option.

### systemd user unit

Users will probably want to run *mailnag* in a systemd unit. Provided below is an example user unit where *user id* is the numeric ID of the user where this service is installed.

`~/.config/system/user/mailnag.service`
```
[Unit]
Description=Mailnag notification service

[Service]
ExecStart=/usr/bin/mailnag

[Install]
WantedBy=default.target
```

Then [start](Help/Reading.md#control-of-systemd-units) `mailnag.service`.

### XDG

The [mailnag](https://archlinux.org/packages/?name=mailnag) package provides a `/usr/share/applications/mailnag.desktop` file for use with [XDG Autostart](XDG_Autostart.md) that is supported by various desktop environments.

## See also

- [GitHub project](https://github.com/pulb/mailnag)
- [Changelog](https://github.com/pulb/mailnag/wiki/Mailnag-Changelog)
