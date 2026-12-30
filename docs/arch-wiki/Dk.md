---
title: "dk"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Dk"
license: "GFDL-1.3-or-later"
categories: ["Dynamic window managers", "Tiling window managers"]
revision: 868215
updated: "2026-03-05"
---

# dk

> **This article is being considered for redirection to [Window manager#List of window managers](Window_manager.md#list-of-window-managers).** **Notes:** Short page, not improved months after flagging for expansion. (Discuss in [Talk:Dk](https://wiki.archlinux.org/title/Talk:Dk))

**Related articles**

- [Window manager](Window_manager.md)

[dk](https://bitbucket.org/natemaia/dk/src/master/) is a list-based tiling window manager in the vein of dwm, bspwm and xmonad. It describes itself as heavily scriptable and tinker friendly, featuring dynamic workspaces, diverse layouts, sane support for [ICCCM](https://en.wikipedia.org/wiki/Inter-Client_Communication_Conventions_Manual), [EWMH](https://specifications.freedesktop.org/wm-spec/latest/), motif, and more.

## Installation

Install [dk](https://aur.archlinux.org/packages/dk/) (AUR) for the window manager and [sxhkd](Sxhkd.md) for the X hotkey daemon, since dk has no keybind support by itself.

> **Tip:** [Upstream instructions](https://bitbucket.org/natemaia/dk/src/master/README.md) can also be followed, but will install files without having [pacman](https://wiki.archlinux.org/title/Pacman) keeping track of them.

## Starting

Run `dk` using [xinit](Xinit.md).

## Configuration

The example configurations for dk and sxhkd respectively are situated in `/usr/share/doc/dk/` as `dkrc` and `sxhkdrc`. Both have to be under `$XDG_CONFIG_HOME/dk/` and be executable. You may edit these files to your liking.

Read dk(1) and [sxhkd(1)](https://man.archlinux.org/man/sxhkd.1) for further documentation on configuration.
