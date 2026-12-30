---
title: "FuseISO"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/FuseISO"
license: "GFDL-1.3-or-later"
aliases: ["Mounting images as user"]
categories: ["FUSE"]
revision: 812548
updated: "2024-07-16"
---

# FuseISO

[FuseISO](https://sourceforge.net/projects/fuseiso/) is a [FUSE](FUSE.md) module to let unprivileged users mount [ISO](https://en.wikipedia.org/wiki/ISO_9660) filesystem images (*.iso*, *.nrg*, *.bin*, *.mdf* and *.img*).

## Installation

[Install](Help/Reading.md#installation-of-packages) the [fuseiso](https://archlinux.org/packages/?name=fuseiso) package.

## Usage

### Mounting

To mount an image:

```
$ fuseiso image directory
```

The destination mount point must be writable and have no other mounted files or devices to it.

Run `fuseiso -h` for all the available options.

### Unmounting

To unmount the image:

```
$ fusermount -u directory
```

The command can be used to disconnect other storage devices mounted by other mount tools.

## Integration

### GNOME Files

For users of GNOME there is an easy way of using fuseiso from the nautilus-context menu.

First you will need the [actions-for-nautilus-git](https://aur.archlinux.org/packages/actions-for-nautilus-git/) (AUR) package, then you need to save the following scripts to a folder of your choice (e.g. `~/.local/bin/`):

`filemanager-actions-iso-mount.sh`
```
#!/bin/sh

FILE=$(basename "$1")
MOUNTPOINT="$HOME/Desktop/$FILE"

fuseiso -p "$1" "$MOUNTPOINT"
```

`filemanager-actions-iso-umount.sh`
```
#!/bin/sh

FILE=$(basename "$1")
MOUNTPOINT="$HOME/Desktop/$FILE"

fusermount -u "$MOUNTPOINT"
```

Make them [executable](Help/Reading.md#make-executable). Now, start *Actions for Nautilus*.

Add a new action with the following settings:

- On the *Basic* tab:
  - Label for the command: *Mount ISO*
  - Command line to execute: */path_to_scripts/filemanager-actions-iso-mount.sh %F*
  - Current working directory: *%d*
- On the *Path patterns* tab, add each of the following patterns:
  - *\*.iso*
  - *\*.nrg*
  - *\*.bin*
  - *\*.img*
  - *\*.mdf*

With this action you can mount ISO-images to your Desktop. It will create a folder in ~/Desktop with the name of the iso. fuseiso will mount the iso to this folder.

And a second one:

- On the *Basic* tab:
  - Label for the command: *Unmount ISO*
  - Command line to execute: */path_to_scripts/filemanager-actions-iso-umount.sh %F*
  - Current working directory: *%d*
- On the *Path patterns* tab, add each of the following patterns:
  - *\*.iso*
  - *\*.nrg*
  - *\*.bin*
  - *\*.img*
  - *\*.mdf*

This second action will unmount the mounted iso and remove the folder from the desktop.

Save the configuration then restart Nautilus with *nautilus -q* in a Terminal window.

Sometimes you have to logout to be able to mount any image of the given types simply by right clicking it in Files and selecting *Mount ISO*. To unmount it again, just right click the corresponding folder on your desktop and select *Unmount ISO*.

### Nemo

[Nemo](Nemo.md) as a file browser has a packaged function on right click to mount an iso with the [gnome-disk-utility](https://archlinux.org/packages/?name=gnome-disk-utility) package. unmount is done by clicking on the respective icon of the mounted iso, just like one would do for USB drives.
