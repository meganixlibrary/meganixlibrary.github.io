---
title: "Textadept"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Textadept"
license: "GFDL-1.3-or-later"
categories: ["Text editors"]
revision: 840174
updated: "2025-07-05"
---

# Textadept

[Textadept](https://foicica.com/textadept/) describes itself as "a fast, minimalist, and remarkably extensible cross-platform text editor".

With a very lightweight code base written in C, it relies on Lua for its extensibility. The editor works both in a graphical (GTK) and in a CLI environment (Curses).

## Installation

[Install](Help/Reading.md#installation-of-packages) the [textadept](https://aur.archlinux.org/packages/textadept/) (AUR) package. It features 2 executables:

- *textadept*
- *textadept-curses*

The *curses* version runs in a CLI environment.

## Configuration

On first start, Textadept will create a `~/.textadept` folder. You can edit `~/.textadept/init.lua` to start customizing the editor. From there you can define new functions, key bindings, themes, and even modules, as explained in the [manual](https://foicica.com/textadept/manual.html) and the [API](https://foicica.com/textadept/api.html).

[Textadept sample configuration](https://gist.github.com/cg00001/8f7732a88d06a40d7e5735397c817e5a#file-init-lua)

## Modules

By default, Textadept features modules for its core only, that is ANSI C, Lua and itself, however the AUR package also embeds some of the [official modules](https://github.com/orbitalquark?tab=repositories&q=textadept-).

More contributed modules and functions are listed in the [wiki](https://github.com/orbitalquark/textadept/wiki).

A convenient way to install modules is by cloning the repository in `~/.textadept/modules`. For instance you can fetch *textadept-vi* from there:

```
$ cd ~/.textadept/modules
$ git clone https://github.com/jugglerchris/textadept-vi.git
```

You can easily keep up to date all your modules with version control tools.

## See also

- [Manual](https://foicica.com/textadept/manual.html)
- [Default key bindings](https://foicica.com/textadept/api.html#textadept.keys)
- [API](https://foicica.com/textadept/api.html)
- [Wiki](https://github.com/orbitalquark/textadept/wiki)
