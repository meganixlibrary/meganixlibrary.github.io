---
title: "GNOME/Gedit"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/GNOME/Gedit"
license: "GFDL-1.3-or-later"
aliases: ["Gedit"]
categories: ["GNOME", "Text editors"]
revision: 888748
updated: "2026-10-25"
---

# GNOME/Gedit

[gedit](https://en.wikipedia.org/wiki/gedit) is a general-purpose text editor for GNOME.

## Installation

[Install](../Help/Reading.md#installation-of-packages) the [gedit](https://archlinux.org/packages/?name=gedit) package.

Gedit can use multiple spell checking dictionaries, see [Language checking](../Language_checking.md).

## Configuration

### Do not end files with a new line

If you want to ensure that gedit does not end files with a newline, execute the following:

```
$ gsettings set org.gnome.gedit.preferences.editor ensure-trailing-newline false
```

### Save backup versions of edited files

If desired, gedit can create a backup copy of an edited file - the contents of the backup file will be the same as the contents of the original file before the edit was made and then saved. The backup file's name will be the same as original file's name but suffixed with a ~ symbol. Hence, for the file called `file1` the backup copy would have the name `file1~`. Backup files are hidden by default.

To enable this behaviour, access gedit's Preferences panel (for GNOME Shell users, this can be found in gedit's global menu). In the preferences panel, click on the *Editor* tab and tick the option *Create a backup copy of files before saving.*

### Syntax highlighting

Gedit comes out-of-box with several syntax highlight thanks to [gtksourceview4](https://archlinux.org/packages/?name=gtksourceview4), so this section show exceptions.

#### PKGBUILD

[Install](../Help/Reading.md#installation-of-packages) [gtksourceview4-pkgbuild](https://aur.archlinux.org/packages/gtksourceview4-pkgbuild/) (AUR) to have syntax highlight in [PKGBUILDs](https://wiki.archlinux.org/title/PKGBUILD).

## See also

- [Apps/Gedit - GNOME Wiki!](https://wiki.gnome.org/Apps/Gedit)
