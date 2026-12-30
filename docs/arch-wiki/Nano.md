---
title: "nano"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Nano"
license: "GFDL-1.3-or-later"
categories: ["Text editors", "Console applications", "GNU"]
revision: 844329
updated: "2025-08-16"
---

# nano

[GNU nano](https://www.nano-editor.org/) (or nano) is a text editor which aims to introduce a simple interface and intuitive command options to console based text editing. *nano* supports features including colorized syntax highlighting, DOS/Mac file type conversions, spellchecking and [UTF-8](https://en.wikipedia.org/wiki/UTF-8) encoding. *nano* opened with an empty buffer typically occupies a few MiB of resident memory.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [nano](https://archlinux.org/packages/?name=nano) package.

## Configuration

The look, feel, and function of nano is typically controlled by way of either command-line arguments, or configuration commands within the file `~/.config/nano/nanorc`.

A sample configuration file is installed upon program installation and is located at `/etc/nanorc`. To customize your nano configuration, first create a local copy at `~/.config/nano/nanorc`:

```
$ mkdir ~/.config/nano
$ cp /etc/nanorc ~/.config/nano/nanorc
```

Proceed to establish the nano console environment by setting and/or unsetting commands within `~/.config/nano/nanorc` file.

> **Tip:** [nanorc(5)](https://man.archlinux.org/man/nanorc.5) details the complete list configuration commands available for nano.

### Syntax highlighting

Nano ships with predefined [syntax highlighting](https://en.wikipedia.org/wiki/Syntax_highlighting) rules, defined in `/usr/share/nano/*.nanorc` and `/usr/share/nano/extra/*.nanorc`. To enable them, add the following line to your `~/.config/nano/nanorc` or to `/etc/nanorc`:

```
include "/usr/share/nano/*.nanorc"
include "/usr/share/nano/extra/*.nanorc"
```

For syntax highlighting enhancements which replace and expand the defaults, [install](Help/Reading.md#installation-of-packages) [nano-syntax-highlighting](https://archlinux.org/packages/?name=nano-syntax-highlighting) or [nano-syntax-highlighting-git](https://aur.archlinux.org/packages/nano-syntax-highlighting-git/) (AUR) and, additionally to the above setting, also add:

```
include "/usr/share/nano-syntax-highlighting/*.nanorc"
```

#### Forth

See <https://paste.xinu.at/wc17YG/> for [Forth](https://en.wikipedia.org/wiki/Forth_%28programming_language%29) highlighting.

#### PKGBUILD

Save <https://paste.xinu.at/4ss/> (similar to Arch's old svntogit server) to `/etc/nano/pkgbuild.nanorc` and include it:

```
include "/etc/nano/pkgbuild.nanorc"
```

> **Tip:** [nano-syntax-highlighting](https://archlinux.org/packages/?name=nano-syntax-highlighting) has an alternative version.

### Suspension

Suspending (i.e. sending nano to the background) is enabled by default, however the default keybind is changed from `Ctrl+z` to `Ctrl+t` `Ctrl+z` and it must be changed if the old behavior is desired. This can be done by checking the `Key bindings` section.

## Usage

Shortcuts can be viewed from inside *nano*. See the nano online help files via `Ctrl+g` within nano and the [nano Command Manual](https://www.nano-editor.org/dist/latest/nano.html) for complete descriptions and additional support.

See also the [cheatsheet for nano](https://www.nano-editor.org/dist/latest/cheatsheet.html).

### Special functions

Keyboard shortcuts representing commonly used functions are listed along the bottom two lines of the nano screen.

They can be toggled by:

- `Ctrl` for `^` based shortcuts
- *`Meta`* (typically `Alt`) or `Esc` for `M-` based shortcuts

> **Tip:** [Feature Toggles](https://www.nano-editor.org/dist/latest/nano.html#Feature-Toggles) lists the global toggles available for nano.

## Tips and tricks

### Replacing vi with nano

To replace vi with nano as the default text editor for commands such as [visudo](Sudo.md#using-visudo), set the `VISUAL` and `EDITOR` [environment variables](Environment_variables.md#defining-variables), for example:

```
export VISUAL=nano
export EDITOR=nano
```

## Troubleshooting

### Hijacked keybindings

Some window managers have keybindings that conflict with nano, for example `Alt+Enter`. Remove or remap them to e.g `Super` (with [dconf](https://archlinux.org/packages/?name=dconf) for [mutter](https://archlinux.org/packages/?name=mutter), [muffin](https://archlinux.org/packages/?name=muffin) and [marco](https://archlinux.org/packages/?name=marco)) and restart the window manager.

## See also

- [nano (text editor)](https://en.wikipedia.org/wiki/Nano_%28text_editor%29) - Wikipedia Entry
- [GNU nano Homepage](https://www.nano-editor.org/) - Official Site
- [GNU nano Bugs](https://savannah.gnu.org/bugs/?group=nano) - Bug Reporting
- [Improved Nano Syntax Highlighting Files](https://github.com/scopatz/nanorc)
