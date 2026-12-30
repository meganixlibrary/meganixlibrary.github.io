---
title: "Common Desktop Environment"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Common_Desktop_Environment"
license: "GFDL-1.3-or-later"
aliases: ["CDE"]
categories: ["Desktop environments"]
revision: 858497
updated: "2025-12-22"
---

# Common Desktop Environment

The [Common Desktop Environment](https://en.wikipedia.org/wiki/Common_Desktop_Environment) is a [desktop environment](Desktop_environment.md) for Unix and OpenVMS, based on the Motif widget toolkit. It was part of the UNIX98 Workstation Product Standard, and was long the "classic" Unix desktop associated with commercial Unix workstations. Despite being a legacy environment, it is still kept alive with support for Linux systems as well.

## Installation

The base CDE system is [installed](Help/Reading.md#installation-of-packages) through the [cdesktopenv](https://aur.archlinux.org/packages/cdesktopenv/) (AUR) package.

## Usage

CDE requires [rpcbind(8)](https://man.archlinux.org/man/rpcbind.8) to be running. Start the `rpcbind.service` unit before login.

### dtlogin

The [cdesktopenv](https://aur.archlinux.org/packages/cdesktopenv/) (AUR) package supplies `dtlogin.service` which upon [starting](Help/Reading.md#control-of-systemd-units) will launch the CDE [login manager](Display_manager.md).

### xinit

CDE can be directly launched with `startx` (install [xorg-xinit](https://archlinux.org/packages/?name=xorg-xinit)):

```
$ export PATH=$PATH:/usr/dt/bin
$ export LANG=C
$ startx /usr/dt/bin/Xsession
```

## See also

- [Common Desktop Environment Wiki](https://sourceforge.net/p/cdesktopenv/wiki/Home/)
