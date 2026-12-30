---
title: "D-Bus"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/D-Bus"
license: "GFDL-1.3-or-later"
aliases: ["Dbus"]
categories: ["System administration"]
revision: 862897
updated: "2026-01-26"
---

# D-Bus

> **This article or section needs expansion.** **Reason:** Mention disabling of dbus services through use of `systemctl mask` and overrides in `/etc/dbus-1/services` (Discuss in [Talk:D-Bus](https://wiki.archlinux.org/title/Talk:D-Bus))

[D-Bus](https://en.wikipedia.org/wiki/D-Bus) is a message bus system that provides an easy way for inter-process communication. It consists of a daemon, which can be run both system-wide and for each user session, and a set of libraries to allow applications to use D-Bus.

[dbus](https://archlinux.org/packages/?name=dbus) is pulled and installed as a dependency of [systemd](https://archlinux.org/packages/?name=systemd) and user session bus is [started automatically](https://archlinux.org/news/d-bus-now-launches-user-buses/) for each user.

## Implementations

Arch provides two D-Bus message broker implementations. Initially, the user will be asked to choose a desired *dbus-units* provider during installation of [systemd](https://archlinux.org/packages/?name=systemd) package. Only one implementation can be installed at a time.

### dbus-broker

[dbus-broker](https://github.com/bus1/dbus-broker) is currently the default implementation for Arch [\[1\]](https://archlinux.org/news/making-dbus-broker-our-default-d-bus-daemon/) [\[2\]](https://rfc.archlinux.page/0025-dbus-broker-default/). It is a drop-in replacement for the [reference implementation](D-Bus.md#reference-implementation), which aims "to provide high performance and reliability, while keeping compatibility to the D-Bus reference implementation".

Select [dbus-broker-units](https://archlinux.org/packages/?name=dbus-broker-units) when asked for *dbus-units* provider, or [install](Help/Reading.md#installation-of-packages) it explicitly.

> **Note:** *dbus-broker* currently does not have [support](https://github.com/bus1/dbus-broker/pull/286) for [AppArmor](AppArmor.md). However, officially supported kernels [do not support AppArmor mediation for D-Bus](AppArmor.md#differences-between-linux-distributions), either.

### Reference implementation

[The reference implementation](https://wiki.freedesktop.org/www/Software/dbus/) is still officially supported by Arch.

Select [dbus-daemon-units](https://archlinux.org/packages/?name=dbus-daemon-units) when asked for *dbus-units* provider, or [install](Help/Reading.md#installation-of-packages) it explicitly.

## Tips and tricks

### Override dbus service

This is useful when specifying a particular service among other services providing the same well-known bus name. See [KeePass#Autostart](KeePass.md#autostart) and [KDE Wallet#Automatic D-Bus activation](KDE_Wallet.md#automatic-d-bus-activation) for example.

D-Bus services can be masked by setting `Exec=/bin/false` in service files of `$XDG_DATA_HOME/dbus-1/services`. For example, to mask gvfsd,

```
$ cp /usr/share/dbus-1/services/org.gtk.vfs.Daemon.service ~/.local/share/dbus-1/services
$ sed -i 's|^Exec=.*|Exec=/bin/false|' ~/.local/share/dbus-1/services/org.gtk.vfs.Daemon.service
```

If the service is already launched, the override will not work. The existing service's process must be killed, or launched earlier.

## Debugging

- **Bustle** — Draws sequence diagrams of D-Bus activity. It shows signal emissions, method calls and their corresponding returns, with time stamps for each individual event and the duration of each method call.
  <https://apps.gnome.org/Bustle/> || [bustle](https://archlinux.org/packages/?name=bustle)

- **D-Feet** — Easy to use D-Bus debugger GUI tool. Discontinued.
  <https://wiki.gnome.org/Apps/DFeet> || [d-feet](https://aur.archlinux.org/packages/d-feet/) (AUR)

- **D-Spy** — Easy to use D-Bus debugger GUI tool. D-Spy can be used to inspect D-Bus interfaces of running programs and invoke methods on those interfaces.
  <https://apps.gnome.org/Dspy/> || [d-spy](https://archlinux.org/packages/?name=d-spy)

- **Qt D-Bus Viewer** — GUI D-Bus debugger. Can be used to inspect D-Bus services and invoke methods on them.
  <https://doc.qt.io/qt-6/qdbusviewer.html> || [qt6-tools](https://archlinux.org/packages/?name=qt6-tools)

You can also use [busctl(1)](https://man.archlinux.org/man/busctl.1) from [systemd](Systemd.md).

## See also

- <https://freedesktop.org/wiki/Software/dbus/>
- <https://freedesktop.org/wiki/IntroductionToDBus/>
- <https://uyha.github.io/technical/dbus-systemd.html> systemd uses DBus as the mechanism to interact with it. This article introduces just enough DBus concepts and the usage of `busctl` to communicate with systemd.
