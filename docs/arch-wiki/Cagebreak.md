---
title: "Cagebreak"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Cagebreak"
license: "GFDL-1.3-or-later"
categories: ["Wayland compositors"]
revision: 857661
updated: "2025-12-20"
---

# Cagebreak

**Related articles**

- [Wayland#Compositors](Wayland.md#compositors)
- [Window manager](Window_manager.md)
- [Ratpoison](Ratpoison.md)
- [Stumpwm](Stumpwm.md)

[Cagebreak](https://github.com/project-repo/cagebreak) is a manually tiling compositor for [Wayland](Wayland.md), based on [cage](https://archlinux.org/packages/?name=cage) and inspired by [ratpoison](Ratpoison.md), which is easily controlled through the keyboard and a UNIX domain socket.

## Installation

[Install](Help/Reading.md#installation-of-packages) [cagebreak](https://aur.archlinux.org/packages/cagebreak/) (AUR) or [cagebreak-bin](https://aur.archlinux.org/packages/cagebreak-bin/) (AUR). Alternatively, download the [release tarball](https://github.com/project-repo/cagebreak/releases/latest) or clone the [repository](https://github.com/project-repo/cagebreak).

### Optional dependencies

- [wl-clipboard](https://archlinux.org/packages/?name=wl-clipboard) for copy/paste capabilities
- [xorg-xwayland](https://archlinux.org/packages/?name=xorg-xwayland) for allowing [Xorg](Xorg.md) applications to run under cagebreak

## Configuration

The general configuration for cagebreak is located in `$XDG_CONFIG_PATH/cagebreak/config`. This defaults to `~/.config/cagebreak/config`.

Read [cagebreak-config(5)](https://github.com/project-repo/cagebreak/tree/master/man/cagebreak-config.5.md) for detailed information. Note that you can also add configuration by using [#Interaction through socket](Cagebreak.md#interaction-through-socket).

An example configuration file may be found on [GitHub](https://github.com/project-repo/cagebreak/tree/master/examples/config).

## Usage

Start *cagebreak* like any other binary.

### Getting started

The following is an example of how to install and use cagebreak with the configuration file provided on [GitHub](https://github.com/project-repo/cagebreak/tree/master/examples/config).

1. Follow [#Installation](Cagebreak.md#installation).
2. Copy the example configuration from [GitHub](https://github.com/project-repo/cagebreak/tree/master/examples/config) to `$XDG_CONFIG_PATH/cagebreak/config`. Documentation is provided in [cagebreak-config(5)](https://github.com/project-repo/cagebreak/tree/master/man/cagebreak-config.5.md).
3. Install [xterm](https://archlinux.org/packages/?name=xterm) or replace `xterm` with your preferred terminal emulator in the configuration file.
4. Run `XKB_DEFAULT_LAYOUT=us cagebreak` or [autostart](Autostarting.md) it to run cagebreak on login (see [#Keyboard layout](Cagebreak.md#keyboard-layout) for details).
5. Cagebreak should start up and display the terminal emulator you specified above. Press `C-t` `t` to open a new terminal or `C-t` `S` to split the screen. You can also use `Alt-n` to switch to the workspace `n`. For a full list of available keybindings, read the configuration file and [cagebreak-config(5)](https://github.com/project-repo/cagebreak/tree/master/man/cagebreak-config.5.md).
6. If you wish, you may also interact with cagebreak using the UNIX domain socket. See [#Interaction through socket](Cagebreak.md#interaction-through-socket) for further information.
7. Also, please file any bugs you may find:
   - [GitHub issue tracker](https://github.com/project-repo/cagebreak/issues/) or via email as per [the SECURITY.md](https://github.com/project-repo/cagebreak/blob/master/SECURITY.md#email-contact) for cagebreak
   - AUR comments for the [cagebreak-bin](https://aur.archlinux.org/packages/cagebreak-bin/) (AUR) and [cagebreak](https://aur.archlinux.org/packages/cagebreak/) (AUR) PKGBUILDs

### Keyboard layout

Set the environment variable `XKB_DEFAULT_LAYOUT` to the desired keyboard layout. See [cagebreak(1) § ENVIRONMENT](https://github.com/project-repo/cagebreak/blob/master/man/cagebreak.1.md#environment) for further information.

### Interaction through socket

If cagebreak is invoked with the *-e* option, cagebreak opens a UNIX domain socket through which interaction with the compositor is possible at run-time. The path to this socket is stored in the `CAGEBREAK_SOCKET` environment variable. For example, [openbsd-netcat](https://archlinux.org/packages/?name=openbsd-netcat) may be invoked with:

```
$ nc -U $CAGEBREAK_SOCKET
```

to send cagebreak any configuration while it is running. The syntax is identical to the syntax of the configuration file.

Add the *--bs* (bad security) option, if you want to see the names of views over the socket (please consider the security implications on your local system).

## See also

- [GitHub](https://github.com/project-repo/cagebreak)
- [PKGBUILD on GitHub](https://github.com/project-repo/cagebreak-pkgbuild)
- [FAQ on GitHub](https://github.com/project-repo/cagebreak/blob/master/FAQ.md)
