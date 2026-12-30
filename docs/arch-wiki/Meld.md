---
title: "Meld"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Meld"
license: "GFDL-1.3-or-later"
categories: ["Development"]
revision: 873974
updated: "2026-05-14"
---

# Meld

**Meld** — A visual diff and merge tool targeted at developers.

<https://meldmerge.org/> || [meld](https://archlinux.org/packages/?name=meld)

## Description

Meld helps you compare files, directories, and version controlled projects. It provides two- and three-way comparison of both files and directories, and has support for many popular version control systems.

*Meld helps you review code changes and understand patches. It might even help you to figure out what's going on in that merge you keep avoiding.*

## Installation

### Arch

[Install](Help/Reading.md#installation-of-packages) the [meld](https://archlinux.org/packages/?name=meld) package for the stable version.

Or the [meld-git](https://aur.archlinux.org/packages/meld-git/) (AUR) for the latest commit version.

### Flatpak

Also available as a Flatpak from [Flathub](Flatpak.md).

> **Tip:** If you have not already set up Flatpak, [install](Help/Reading.md#installation-of-packages) the [flatpak](https://archlinux.org/packages/?name=flatpak) package.

You can install Meld with:

```
$ flatpak install flathub org.gnome.Meld
```

To run the Flatpak version:

```
$ flatpak run org.gnome.Meld
```

> **Warning:** If you plan to use Meld as a git difftool, the native Arch package is recommended to simplify path resolution and integration.

## Usage

Meld can be launched from the terminal or the application menu of your desktop environment.

You can interact with meld via terminal or GUI

### Usage example

Comparing two files via terminal

```
$ meld file1.txt file2.txt
```

Comparing two files via GUI

```
New comparison > File > Choose file1.txt and file2.txt > Compare
```

## Version Control Systems Integration

Meld integrates with many version control systems to let you review local changes and perform simple version control tasks.

### Git configuration

Meld can be set as the default difftool and mergetool for [Git](Git.md).

Run the following commands to configure Git to use Meld:

```
git config --global diff.guitool meld
git config --global merge.tool meld
```

Or edit your `~/.gitconfig` manually:

`~/.gitconfig`
```
[diff]
    guitool = meld
[merge]
    tool = meld
```

### SVN

Is possible to use Meld with [Subversion](Subversion.md).

> **Tip:** Make sure [subversion](https://archlinux.org/packages/?name=subversion) package installed on your machine.

Use command:

```
svn diff --diff-cmd meld nome_file
```

## File Managers Integration

### Nautilus

To add "Compare" options to the context menu in [Nautilus](GNOME/Files.md), install the [nautilus-compare](https://aur.archlinux.org/packages/nautilus-compare/) (AUR) package. Restart Nautilus for changes to take effect.

### Thunar

In [Thunar](Thunar.md), you can set up a [custom action](Thunar.md#custom-actions).

1. Go to Edit > Configure custom actions.
2. Add a new action.
3. Command: `meld %F`
4. Appearance conditions: Check "Directories" and "Text files".

## Tips and tricks

### Color Schemes

Meld supports syntax highlighting for a better visualization.

Specific color preferences can be changed inside Meld via the Preferences menu.

## Troubleshooting

### Missing Context Menu in Nautilus

If the context menu items do not appear after installing [nautilus-compare](https://aur.archlinux.org/packages/nautilus-compare/) (AUR), ensure you have restarted the file manager completely:

```
$ nautilus -q
```

Or try rebooting your machine.

## See also

- [Official Documentation](https://meldmerge.org/help/)
- [FlatHub page](https://flathub.org/en/apps/org.gnome.meld)
