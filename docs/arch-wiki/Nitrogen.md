---
title: "Nitrogen"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Nitrogen"
license: "GFDL-1.3-or-later"
categories: ["Image", "Eye candy"]
revision: 859662
updated: "2026-01-01"
---

# Nitrogen

**Related articles**

- [feh](Feh.md)

[Nitrogen](https://github.com/l3ib/nitrogen/) is a fast and lightweight (GTK2) desktop background browser and setter for X Window.

## Installation

[Install](https://wiki.archlinux.org/title/Arch_User_Repository#Installing_and_upgrading_packages) the [nitrogen](https://aur.archlinux.org/packages/nitrogen/) (AUR) package.

## Usage

Run `nitrogen --help` for full details. The following examples will get you started:

### Setting wallpaper

To view and set the desired wallpaper from a specific directory recursively, run:

```
$ nitrogen /path/to/image/directory/
```

To view and set the desired wallpaper from a specific directory non-recursively, run:

```
$ nitrogen --no-recurse /path/to/image/directory/
```

### Restoring wallpaper

To restore the chosen wallpaper during subsequent sessions, [autostart](Autostarting.md) the following command:

```
$ nitrogen --restore &
```

## Troubleshooting

### Freeze with dual monitors

Remove the current nitrogen configuration: [\[1\]](https://bbs.archlinux.org/viewtopic.php?id=46245)

```
$ rm -r ~/.config/nitrogen/
```
