---
title: "Rofi"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Rofi"
license: "GFDL-1.3-or-later"
categories: ["Application launchers"]
revision: 873956
updated: "2026-05-14"
---

# Rofi

**Related articles**

- [List of applications/Other#Application launchers](List_of_applications/Other/desktop-environments.md#application-launchers)

[Rofi](https://github.com/davatorium/rofi) is a window switcher, run dialog, ssh-launcher and [dmenu](Dmenu.md) replacement that started as a clone of [simpleswitcher](https://github.com/seanpringle/simpleswitcher), written by [Sean Pringle](https://github.com/seanpringle) and later expanded by [Dave Davenport](https://github.com/DaveDavenport).

## Installation

[Install](Help/Reading.md#installation-of-packages) the [rofi](https://archlinux.org/packages/?name=rofi) package.

## Configuration

To know more about rofi and its usage read the [rofi(1)](https://man.archlinux.org/man/rofi.1) man page.

There are two methods of setting configuration options:

- Local configuration. Normally, depending on XDG, in `~/.config/rofi/config.rasi`.
- Command line options:

```
$ rofi -combi-modi window,drun,ssh -theme solarized -font "hack 10" -show combi
```

can be expressed in a configuration file like this:

```
configuration {
 modi: "window,drun,ssh,combi";
 font: "hack 10";
 combi-modi: "window,drun,ssh";
 }
@theme "solarized"
```

To get a full list of options for `config.rasi` file run `rofi -dump-config`. You can write the output of the command directly to your configuration file while running `rofi -dump-config > ~/.config/rofi/config.rasi`

> **Note:** [i3](I3.md) users be aware that putting commas in the *i3* configuration file can cause issues. To bind a key to launch *rofi*, either use a configuration file or replace the commas with `#`, e.g. `rofi -combi-modi window#drun#ssh`.

### Icons

It is possible to use icons to display with their corresponding entries. Assuming you have [papirus-icon-theme](https://archlinux.org/packages/?name=papirus-icon-theme) installed, with `-show-icons` and defining the icon theme with `-icon-theme`, you can have *rofi* display icons and do the following:

```
$ rofi -combi-modi window,drun,ssh -theme solarized -font "hack 10" -show combi -icon-theme "Papirus" -show-icons
```

## Custom themes

You can preview and apply themes for *rofi* with

```
$ rofi-theme-selector
```

The [rofi-theme(5)](https://man.archlinux.org/man/rofi-theme.5) man page contains extensive instructions on how to theme rofi, using a custom, CSS-like language. This page contains additional informations on the layout system used by rofi, the precise syntax used to theme rofi, as well as additional instructions to theme most of rofi's properties. Rofi's theme system can be simple (the default [dmenu](Dmenu.md) theme is around 30 lines of CSS) but is flexible enough to create various interactive, widget-like applets and menus, like [rofi-advanced](https://github.com/adi1090x/rofi).

### Contributed themes

Rofi comes with several official themes stored in `/usr/share/rofi/themes`, and more user themes can be found at the [rofi-themes](https://github.com/davatorium/rofi-themes) repository.

Load up an official theme, or download a *.rasi* user theme and place it in `~/.config/rofi/example.rasi` on the command line:

```
$ rofi options -theme example
```

Alternatively, in your configuration file outside of the `configuration { }` block:

```
@theme "example"
```

## Tips and tricks

### Rofi as dmenu replacement

If called as [dmenu](Dmenu.md) (via a symlink), *rofi* acts like *dmenu*. Then, programs that call *dmenu* from a script (like *passmenu* from [pass](Pass.md)) will use *rofi* instead of *dmenu*. The exact behavior of `rofi` in *dmenu* mode is described in [rofi-dmenu(5)](https://man.archlinux.org/man/rofi-dmenu.5).

To approximate the look of [dmenu](Dmenu.md), copy the file `/usr/share/rofi/themes/dmenu.rasi` shipped by default in the [rofi](https://archlinux.org/packages/?name=rofi) package to the rofi configuration directory (usually `~/.config/rofi`) and enable it by appending `@theme "dmenu.rasi"` at the end of `config.rasi` or with the `-theme dmenu` option on the command line.

### Execute shell commands from rofi

If you want the ability to run [shell](Command-line_shell.md) commands or use your own scripts directly from *rofi* with seeing the output, then ensure following:

Define `-run-shell-command '{terminal} -e SHELL -ic "{cmd} && read"` where `SHELL` is your shell (e.g. bash, zsh). This allows you to enter the command on the inputbar followed by `Shift+Enter`. The terminal stays open until the next keypress.

This is an example with the recommended escaping sequence for *i3*:

```
bindsym $mod+d exec --no-startup-id rofi -show drun -run-shell-command '{terminal} -e zsh -ic "{cmd} && read"'
```

### Unicode selection integration

Install [rofimoji](https://archlinux.org/packages/?name=rofimoji) for a Unicode emoji/character picker integrated with *rofi*. See the [project's README](https://github.com/fdw/rofimoji#readme) for [usage](https://github.com/fdw/rofimoji#usage) and [configuration](https://github.com/fdw/rofimoji#configuration).

### Emoji selection menu

Install [rofi-emoji](https://archlinux.org/packages/?name=rofi-emoji) for an emoji picker integrated with *rofi*. See the [project's README](https://github.com/Mange/rofi-emoji#readme) for the [usage](https://github.com/Mange/rofi-emoji#usage).

If you encounter rendering issues regarding emojis (rendering as rectangles for example), you should install [ttf-symbola](https://aur.archlinux.org/packages/ttf-symbola/) (AUR), [noto-fonts-cjk](https://archlinux.org/packages/?name=noto-fonts-cjk), and/or [noto-fonts-emoji](https://archlinux.org/packages/?name=noto-fonts-emoji).

### Rofi as a power management menu

Rofi can be used to perform power management operation with systemd. [Install](Help/Reading.md#installation-of-packages) [rofi-power-menu](https://aur.archlinux.org/packages/rofi-power-menu/) (AUR). The AUR package will insert the rofi-power-menu script into $PATH by default so all that is needed to use it is:

```
$ rofi -show p -modi p:rofi-power-menu
```

If you decide to not use the AUR package and clone it manually then you will have to tell rofi where to find *rofi-power-menu* executable. For example, if the executable is in `$HOME/.rofi-power-menu`:

```
$ rofi -show p -modi p:$HOME/.rofi-power-menu
```

You can also put the executable in the PATH, and pass only its name.

To show default symbols, you may need to install [ttf-nerd-fonts-symbols](https://archlinux.org/packages/?name=ttf-nerd-fonts-symbols).

For more information, read the [README](https://github.com/jluttine/rofi-power-menu#readme) file in the repository.

### Rofi as a Clipboard Manager

Rofi can be used as a X11 clipboard manager using [Greenclip](Greenclip.md) or [clipmenu](https://archlinux.org/packages/?name=clipmenu). For Greenclip install the [rofi-greenclip](https://aur.archlinux.org/packages/rofi-greenclip/) (AUR) package. For [Wayland](Wayland.md), [cliphist](https://archlinux.org/packages/?name=cliphist) is a good alternative.

### Rofi as a calculator

Rofi can be used as a calculator with natural language input, unit conversions, and currency conversions using the [rofi-calc](https://archlinux.org/packages/?name=rofi-calc) package.
