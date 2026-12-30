---
title: "Budgie"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Budgie"
license: "GFDL-1.3-or-later"
categories: ["Desktop environments"]
revision: 883780
updated: "2026-08-22"
---

# Budgie

**Related articles**

- [Desktop environment](Desktop_environment.md)
- [Display manager](Display_manager.md)
- [Window manager](Window_manager.md)
- [GTK](GTK.md)

Budgie is a desktop environment, formerly a project within Solus, becoming independent under the newly formed [Buddies of Budgie](https://buddiesofbudgie.org/) organization in January 2022. It uses [GTK](GTK.md) for widgets, and is written in [C](C.md) and Vala. As of Budgie 10.10, a huge leap to Wayland was made and Xorg support was instantaneously dropped.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [budgie](https://archlinux.org/groups/x86_64/budgie/) package group to install all first-party components of the desktop. The individual [budgie-desktop](https://archlinux.org/packages/?name=budgie-desktop) package. Installed alongside as runtime dependencies are [budgie-desktop-services](https://archlinux.org/packages/?name=budgie-desktop-services) for display configuration, and [budgie-control-center](https://archlinux.org/packages/?name=budgie-control-center) for modification of system settings. The following packages are optional, but add additional functionality to the desktop:

- [budgie-desktop-view](https://archlinux.org/packages/?name=budgie-desktop-view): Official implementation of desktop icons
- [network-manager-applet](https://archlinux.org/packages/?name=network-manager-applet): Network management from within the panel
- [blueman](https://archlinux.org/packages/?name=blueman): Bluetooth support

Extra applets developed by the [Ubuntu Budgie](https://ubuntubudgie.org/) team are available in the [budgie-extras](https://archlinux.org/packages/?name=budgie-extras) package - be warned, however, that this package also modifies existing functionality and could cause issues.

### Configuring user directories

Follow the [XDG user directories](XDG_user_directories.md) instructions to create the "well known" user directories like Desktop, Downloads, etc. Logout and log back in for the Budgie menu to detect changes to the configuration.

### File manager

Budgie does not come with a file manager, and one is not installed by default. [GNOME/Files](GNOME/Files.md) (previously Nautilus) works well, and [others are available](List_of_applications/Utilities/files.md#graphical).

## Starting

Choose *Budgie Desktop* session from a [display manager](Display_manager.md) of choice, or start Budgie manually from a non-graphical terminal:

```
$ startbudgielabwc
```

## Usage

You can see your notification backlog, set the system and application volume, view a calendar, and see any currently playing videos or music with the "Raven" sidebar. The "Notifications" section can be accessed quickly with `Super+n` or by clicking on the Notifications applet in the panel, and the "Applets" section can be accessed quickly with `Super+a`. Raven can also be opened by clicking on the "Raven Trigger" applet in the panel, and will be opened to the previously selected pane.

## Theming

Budgie uses GTK for its UI elements, and is thus supported by many GTK themes. Budgie also ships a built-in theme that is only applied to its own elements, such as panels and Raven, which can be toggled in Budgie Desktop Settings. Icon themes and cursor themes can be set in Budgie Desktop Settings as well.

### Customizing themes

Customizing GTK themes requires to build them from source. Each theme will have documentation on how to do so. For example, the Materia theme code can be found in their [repository](https://github.com/nana-4/materia-theme).

#### Forking Materia

Materia comes with hacking and installation instructions. If the theme is already installed from the [materia-gtk-theme](https://archlinux.org/packages/?name=materia-gtk-theme) package, it is recommended to rename the forked version just in case an edit breaks the UI:

`meson_options.txt`
```
option(
  'theme_name',
  type: 'string',
  value: 'Materia-fork',
  description: 'Base theme name',
)
```

##### Making UI changes

The theme is written with [Sass](https://sass-lang.com/). For example, to make all windows have a square border (instead of rounded), change the `$corner-radius` variable:

`src/_theme.scss`
```
$corner-radius: 0px;
```

##### Building and installing

The Sass compiler and the Meson builder are required. Both can be installed from [dart-sass](https://archlinux.org/packages/?name=dart-sass) and [meson](https://archlinux.org/packages/?name=meson) packages. The theme can be built and installed with:

```
$ meson _build
$ meson install -C _build
```

Once installed, the theme can be activated from Budgie Desktop Settings.

## Configuration

Configuration of Budgie Desktop is done through the built-in Budgie Desktop Settings application, and changes to system settings are made through [budgie-control-center](https://archlinux.org/packages/?name=budgie-control-center).

### Changing button layout

Window button layout can be changed using [dconf](https://archlinux.org/packages/?name=dconf), [dconf-editor](https://archlinux.org/packages/?name=dconf-editor) or gsettings.

For example:

```
$ gsettings set com.solus-project.budgie-wm button-layout 'close,minimize,maximize:appmenu'
$ gsettings set com.solus-project.budgie-helper.workarounds fix-button-layout 'close,minimize,maximize:menu'
```

### Use a different window manager

Budgie does not support using a different window manager.

## See also

- [Wikipedia:Budgie (desktop environment)](https://en.wikipedia.org/wiki/Budgie_%28desktop_environment%29)
- [Official Budgie Desktop website](https://buddiesofbudgie.org/)
- [Official git repositories for Budgie development](https://github.com/BuddiesOfBudgie/budgie-desktop)
