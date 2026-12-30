---
title: "Plank"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Plank"
license: "GFDL-1.3-or-later"
categories: ["Application launchers", "Eye candy"]
revision: 888227
updated: "2026-10-18"
---

# Plank

[Plank](https://launchpad.net/plank) is a lightweight and minimal dock. Plank will not work if you are using Wayland.

## Installation

Install [plank](https://archlinux.org/packages/?name=plank) or [plank-git](https://aur.archlinux.org/packages/plank-git/) (AUR) for the development version.

### Running Plank

```
$ plank
```

On [Wayland](Wayland.md), it may fail with the following error:

```
[CRITICAL] [AbstractMain:255] Only X11 environments are supported.
```

In this case, it needs the following [environment variable](Environment_variables.md) to be set[\[1\]](https://bugs.launchpad.net/plank/+bug/1811492):

```
XDG_SESSION_TYPE=x11
```

> **Tip:** This is also needed when you are not using a display manager to start X, e.g. xinit

## Adding new dock icons

- Application icon: drag and drop a shortcut to the dock, or right click a running application's icon and select "Keep in dock".

- Folder or file icon: drag and drop it to the dock.

- Docklets: use their tab in the [Preferences](Plank.md#configuration) dialog.

> **Tip:** Plank stores icons as *.dockitem* launchers in `$XDG_CONFIG_HOME/plank/`.

## Configuration

Preferences can be opened by holding `Ctrl` and right-clicking on the dock. Select *Preferences* in the context menu that opens.

Although the preferences of each dock is stored in the [dconf](https://archlinux.org/packages/?name=dconf) database and not in plain text, sometimes it makes sense to get and store that information anyway and then feed it back at some point. *Eg. backing up the settings or migrating the settings, etc.*

Therefore one may want to save all the docks:

```
$ dconf dump /net/launchpad/plank/docks/ > /path/where/to/save/plank/docks.ini
```

And then one may want to reload the saved settings:

```
$ cat /path/where/saved/plank/docks.ini | dconf load /net/launchpad/plank/docks/
```

### Setting themes

The theme can be changed by selecting a choice in the drop-down menu of *Preferences > Appearance > Theme*. Themes are stored globally under `/usr/share/plank/themes/` or locally under `~/.local/share/plank/themes/`.

These custom themes can be installed to give your plank dock an eyecandy touch. Search for ["plank-theme"](https://aur.archlinux.org/packages?K=plank-theme) on [AUR](https://wiki.archlinux.org/title/Arch_User_Repository), for example [plank-theme-arc](https://aur.archlinux.org/packages/plank-theme-arc/) (AUR) \[[broken link](https://wiki.archlinux.org/title/Help:Procedures#Fix_broken_package_links): package not found\] is an Arc theme for Plank.

### Multiple Docks

It is possible to run multiple plank docks at once.

Directories for each dock are stored under `~/.config/plank/`. Under these directories, there is a directory named 'launchers'. Going further, under this directory, docklets are stored. When the *plank* command is run, it either defaults to the dock1 directory or creates it if it is non-existent. If you were to run:

```
$ plank -n newdock
```

A new directory named 'newdock' would be created under `~/.config/plank` and docklets stored under `~/.config/plank/newdock/launchers/` is displayed on the dock, unless a directory under that name has already been created. This makes it possible to have multiple docks each with their own settings and preferences by specifying the name under the `-n` flag.

For example:

```
$ plank -n primdock 
$ plank -n secondock
```

### Applications Docklet

Plank's Applications Docklet looks for the file 'applications.menu' by default, and if that doesn't exist it will just say "No applications available". Some desktop managers, like cinnamon-desktop do not create this file, but it is very easy to fix.

```
$ ln -s ~/.config/menus/cinnamon-applications.menu ~/.config/menus/applications.menu
```

Luckily the xml format is identical, the only difference is the name. Once you have created the symlink your Applications Docklet should work as expected!
