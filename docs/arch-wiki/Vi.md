---
title: "vi"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Vi"
license: "GFDL-1.3-or-later"
categories: ["Text editors", "Console applications"]
revision: 864922
updated: "2026-02-10"
---

# vi

According to [Wikipedia](https://en.wikipedia.org/wiki/Vi):

*vi* is a screen-oriented text editor originally created for the Unix operating system. The portable subset of the behavior of *vi* and programs based on it, and the ex editor language supported within these programs, is described by (and thus standardized by) the Single Unix Specification and POSIX.

## Installation

The *vi* package is no longer provided. As an alternative, you can use modern implementations, such as [vim](https://archlinux.org/packages/?name=vim) or [neovim](https://archlinux.org/packages/?name=neovim). There is also a compatibility package, [ex-vi-compat](https://archlinux.org/packages/?name=ex-vi-compat), which provides both the line-oriented [text editor](List_of_applications/Documents/text-editors.md) *ex* and *vi* (using symbolic links to *vim*).

## Vi-style software

The key bindings and modes of *vi* have been recreated in various other software:

- [text editors](List_of_applications/Documents/text-editors.md#vi-style-text-editors), the most popular of which being [Vim](Vim.md)
- [file managers](List_of_applications/Utilities/files.md#file-managers) like [lf](Lf.md), [nnn](Nnn.md), [ranger](Ranger.md) and [Vifm](Vifm.md)
- the [Readline](Readline.md#editing-mode) input library (used by [Bash](Bash.md))
- [shells](Command-line_shell.md) like [Zsh](Zsh.md#key-bindings)
- [web browsers](List_of_applications/Internet/web-browsers.md) like [Luakit](Luakit.md), [qutebrowser](Qutebrowser.md) or [vimb](https://archlinux.org/packages/?name=vimb); for [Firefox](Firefox.md) and [Chromium](Chromium.md) there are [browser extensions](Browser_extensions.md#keyboard-shortcuts) available
- document viewer [zathura](Zathura.md)
- most [tiling window managers](Window_manager.md#tiling-window-managers) can be configured for *vi-*style control

## See also

- [vi(1)](https://man.archlinux.org/man/vi.1)
- [vi Tutorial and Reference Guide](https://web.archive.org/web/20140822135551/http://usalug.com/vi.html)
