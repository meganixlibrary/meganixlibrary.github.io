---
title: "feh"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Feh"
license: "GFDL-1.3-or-later"
categories: ["Image"]
revision: 800481
updated: "2024-02-14"
---

# feh

**Related articles**

- [Nitrogen](Nitrogen.md)
- [sxiv](Sxiv.md)

From [Wikipedia](https://en.wikipedia.org/wiki/Feh_%28image_viewer%29):

feh is a lightweight image viewer aimed mainly at users of command line interfaces. Unlike most graphical image viewers, feh does not have any graphical control elements (apart from an optional file name display) which enables it to also be used to display background images on systems running the X window system.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [feh](https://archlinux.org/packages/?name=feh) package.

## Usage

feh is highly configurable. For a full list of options, run `feh --help` or see the [feh(1)](https://man.archlinux.org/man/feh.1) [man page](Man_page.md).

### Browse images

To quickly browse images in a specific directory, you can launch feh with the following arguments:

```
$ feh -g 640x480 -d -S filename /path/to/directory
```

- The `-g` flag forces the images to appear no larger than 640x480
- The `-d` flag draws the file name
- The `-S filename` flag sorts the images by file name

This is just one example; there are many more options available should you desire more flexibility.

> **Tip:** The `--start-at` option will display a selected image in feh while allowing to browse all other images in the directory as well, in their default order, i.e. as if you had run `feh *` and cycled through to the selected image. For example, `feh --start-at ./foo.jpg .` views all images in the current directory, starting with `foo.jpg`.

### Set the wallpaper

`feh` can be used to set the desktop wallpaper, for example for [window managers](Window_manager.md) without this feature such as [Openbox](Openbox.md), [Fluxbox](Fluxbox.md), and [xmonad](Xmonad.md).

The following command is an example of how to set the initial background:

```
$ feh --bg-scale /path/to/image.file
```

Other scaling options include:

```
--bg-tile FILE
--bg-center FILE
--bg-max FILE
--bg-fill FILE
```

To restore the background on the next session, add the following to your startup file (e.g. `~/.xinitrc`, `~/.config/openbox/autostart`, etc.):

```
~/.fehbg &
```

To change the background image, edit the file `~/.fehbg` which gets created after running the command `feh --bg-scale /path/to/image.file` mentioned above.

One can explicitly disable the creation of the `~/.fehbg`, by passing the `--no-fehbg` flag as well.

To setup different wallpapers for different monitors one should pass as many file paths as many monitors are available. For example, for a dual monitor setup it would be:

```
$ feh --bg-center path/to/file/for/first/monitor path/to/file/for/second/monitor
```

### Open SVG images

```
$ feh --conversion-timeout 1 file.svg
```

Note that this requires the [imagemagick](https://archlinux.org/packages/?name=imagemagick) package.

### Random background image

You can have feh set a random wallpaper using the `--randomize` option with one of the `--bg-foo` options, for example:

```
$ feh --bg-fill --randomize ~/.wallpaper/*
```

The above command tells feh to randomize the list of files in the `~/.wallpaper/` directory and set the backgrounds for all available desktops to whichever images are at the front of the randomized list (one unique image for each desktop). You can also do this recursively, if you have your wallpapers divided into subfolders:

```
$ feh --recursive --bg-fill --randomize ~/.wallpaper
```

To set a different random wallpaper from `~/.wallpaper` each session, add the following to your `.xinitrc`:

```
$ feh --bg-max --randomize ~/.wallpaper/* &
```

Another way to set a random wallpaper on each xorg session is to edit your `.fehbg` as following.

`$HOME/.fehbg`
```
feh --bg-max --no-fehbg --randomize ~/.wallpaper/* 
```

> **Tip:** To change wallpapers periodically, use a script (see [while loop](https://mywiki.wooledge.org/BashGuide/TestsAndConditionals#Conditional_Loops_.28while.2C_until_and_for.29)), [cron](Cron.md) job, or [systemd timer](Systemd/Timers.md) to execute the command at the desired interval.

## Troubleshooting

### Using in cron job

To use feh in a [cron](Cron.md) job for randomizing your wallpapers, you must specify the DISPLAY environment variable:

```
DISPLAY=:0 feh --bg-max --randomize ~/.wallpaper/*
```

Note that some display managers like sddm might not save of XAUTHORITY file in `~/.Xauthority` where feh expects it to be, which causes the cronjob to complain about: *"Authorization required, but no authorization protocol specified"*.
