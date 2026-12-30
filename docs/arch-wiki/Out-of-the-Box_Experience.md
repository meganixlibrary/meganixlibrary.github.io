---
title: "Out-of-the-Box Experience"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Out-of-the-Box_Experience"
license: "GFDL-1.3-or-later"
categories: ["GNOME", "KDE", "System administration"]
revision: 883035
updated: "2026-08-09"
---

# Out-of-the-Box Experience

Out-of-the-Box Experience is a setup process before a login manager where a new computer can be configured instead of doing it during install.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [gnome-initial-setup](https://archlinux.org/packages/?name=gnome-initial-setup) package for [GDM](GDM.md) or [plasma-setup-git](https://aur.archlinux.org/packages/plasma-setup-git/) (AUR) for [plasma-login-manager](https://archlinux.org/packages/?name=plasma-login-manager). Additionally [cosmic-initial-setup](https://archlinux.org/packages/?name=cosmic-initial-setup) can be installed for the [COSMIC](COSMIC.md) desktop environment.

## Configuration

### Gnome Initial Setup

First [enable](Help/Reading.md#control-of-systemd-units) [GDM](GDM.md). Initial Setup uses GDM to run. Ensure that the system has no user accounts. GDM will detect the absence of users on boot and launch `gnome-initial-setup`.

### Plasma Setup

Enable `plasma-setup.service`. Next time the computer is booted it will run the setup to create a new user, set system locale and set the theme. After finishing it will create `/etc/plasma-setup-done` to signify that the setup has run.

### Cosmic Initial Setup

To use Cosmic Initial Setup, simply install it and it will run after the next login. The downside of this is that it can't be used to set up new users.

### systemd-firstboot

See [systemd-firstboot](Systemd-firstboot.md).
