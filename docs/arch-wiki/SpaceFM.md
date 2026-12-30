---
title: "SpaceFM"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/SpaceFM"
license: "GFDL-1.3-or-later"
categories: ["File managers"]
revision: 814056
updated: "2024-08-07"
---

# SpaceFM

**Related articles**

- [File manager functionality](File_manager_functionality.md)
- [PCManFM](PCManFM.md)
- [Window manager](Window_manager.md)

> **Note:** The project has not seen any [commits](https://github.com/IgnorantGuru/spacefm) since 2018-03-04: development is abandoned. A [fork](https://github.com/thermitegod/spacefm) is actively maintained.

[SpaceFM](https://ignorantguru.github.io/spacefm/) (a fork of PCManFM) is a lightweight, highly configurable, desktop-independent multi-panel tabbed file and desktop manager. It features a built-in virtual file system, a [udev](Udev.md)-based device manager, a customisable menu system, and [Bash](Bash.md) integration.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [spacefm](https://aur.archlinux.org/packages/spacefm/) (AUR) package.

Or you can use [spacefm-gtk2](https://aur.archlinux.org/packages/spacefm-gtk2/) (AUR) package if you need a GTK 2 version.

## Usage

See the [User's Manual](https://ignorantguru.github.io/spacefm/spacefm-manual-en.html).

### File searches

SpaceFM provides a built-in file search feature similar to [catfish](https://archlinux.org/packages/?name=catfish):

```
$ spacefm -f
```

### Desktop management

SpaceFM includes a lightweight desktop manager. [\[1\]](https://ignorantguru.github.io/spacefm/spacefm-manual-en.html#invocation-desktopmanager). It replaces the desktop menu, adds desktop icons, and sets the wallpaper.

To restore the native window manager menu, open `Desktop preferences`

```
$ spacefm --desktop-pref
```

and enable the `Right click shows WM menu` option in the `Desktop` tab. Consider adding the above command to a keybind and/or the native desktop menu for easy access.

To run SpaceFM as a [daemon](Systemd.md) without it managing the desktop [\[2\]](https://ignorantguru.github.io/spacefm/spacefm-manual-en.html#invocation-daemonmode), use:

```
$ spacefm -d
```

How SpaceFM may be autostarted as a daemon process or to manage the desktop for a standalone [window manager](Window_manager.md) will depend on the window manager itself. Should a window manager not provide an autostart file, edit [xinitrc](Xinit.md#xinitrc) or [xprofile](Xprofile.md).

### Mounting remote hosts

SpaceFM supports mounting remote hosts via [udevil](Udisks.md#mount-helpers). To add a remote host, add the access URL into the URL bar. A terminal window should pop up showing the mounting process which is useful for error tracing.

An overview of the supported remote hosts is available in the [udevil help](https://ignorantguru.github.io/udevil/udevil--help.html). For example to mount a remote FTP server:

```
ftp://user:pass@sys.domain/share
```

## Tips and tricks

### Open archive in app instead of extracting

By default, SpaceFM is configured to extract an archive when double clicking on it. If you instead want to open it with your default archive manager such as [file-roller](https://archlinux.org/packages/?name=file-roller), then select an archive, right-click for context menu, and then: Open / Archive default / Open With App

### Show custom context menu command only on files/folders

If you have a custom context menu command that should be only shown on selection of files or folders, then add the following rules to `Menu Item Properties -> Context`:

```
MIME Type equals true
File Is Dir equals true
File Is Text equals true
```

## Troubleshooting

### Columns are not resizeable

This should only happen on the first start of SpaceFM (GTK 2 version). [\[3\]](https://github.com/IgnorantGuru/spacefm/issues/382)

### Segmentation faults

If SpaceFM crashes with errors such as:

```
localhost kernel: [245086.687050] spacefm[30684]: segfault at 3e8000003e8 ip 00007fc95c586866 sp 00007fffb1dc9cc0 error 4 in libgtk-x11-2.0.so.0.2400.24[7fc95c446000+435000]
```

SpaceFM uses many different GUI elements, and is thus suspectible to a malfunctioning theme (especially in GTK 3). Try a different theme such as Raleigh (default theme). To do so for SpaceFM only, in GTK 2:

```
GTK2_RC_FILES=/usr/share/themes/Raleigh/gtk-2.0/gtkrc spacefm
```

See [\[4\]](https://ignorantguru.github.io/spacefm/spacefm-manual-en.html#invocation-gtkthemes) for details.
