---
title: "sxiv"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Sxiv"
license: "GFDL-1.3-or-later"
categories: ["Image"]
revision: 882416
updated: "2026-07-28"
---

# sxiv

**Related articles**

- [feh](Feh.md)

[sxiv](https://github.com/muennich/sxiv), Simple [X](Xorg.md) Image Viewer is a lightweight and scriptable image viewer written in [C](C.md).

## Installation

[Install](Help/Reading.md#installation-of-packages) one of the following packages:

- [nsxiv](https://archlinux.org/packages/?name=nsxiv), a fork of the now-unmaintained *sxiv* with the purpose of being a (mostly) drop-in replacement for sxiv, maintaining its interface and adding simple, sensible features.
- [sxiv](https://archlinux.org/packages/?name=sxiv), the original package. Unmaintained.

## Usage

### Assigning keyboard shortcuts

*sxiv* supports external key events. First you have to press `Ctrl-x` to send the next key to the external key-handler. The external key-handler requires an executable file `~/.config/sxiv/exec/key-handler` and passes the key combination pressed via argument as well the names of the currently marked images as stdin (or, if none are marked, the currently selected image). An example key-handler is shipped, when installing sxiv: `/usr/share/sxiv/exec/key-handler`. The example is a great start to customize shortcuts.

```
$ mkdir -p ~/.config/sxiv/exec/
$ cp /usr/share/sxiv/exec/key-handler ~/.config/sxiv/exec/key-handler
```

Be sure to mark the script as [executable](Help/Reading.md#make-executable).

In the following example, we will add the bindings `Ctrl+d` to execute `mv filename ~/.trash`, `Ctrl+c` to copy the current images' names to the clipboard with [xclip](https://archlinux.org/packages/?name=xclip), and `Ctrl+w` to set the current wallpaper with [nitrogen](Nitrogen.md). Obviously, some commands may only make sense with a single image as an argument, so you may want to revise this to handle cases when those are passed more than one.

`~/.config/sxiv/exec/key-handler`
```
#!/bin/sh
while read file
do
        fullpath=$(readlink -fn "$file")
        case "$1" in
        "C-d")
                mv "$fullpath" ~/.trash ;;
        "C-c")
                echo -n "$fullpath" | xclip -selection clipboard ;;
        "C-r")
                convert -rotate 90 "$fullpath" "$fullpath" ;;
        "C-w")
                nitrogen --save --set-zoom-fill "$fullpath" ;;
        "C-y")
                xclip -selection clipboard -t image/png "$fullpath" ;;
        esac
done
```

Create `.trash` folder if it does not exist:

```
$ mkdir ~/.trash
```

> **Tip:** You may want to use a [standards-compliant trashcan](Trash_management.md#tools) rather than `mv "$2" ~/.trash`.

## Tips and tricks

### Browse through images in directory after opening a single file

*sxiv*'s developer was requested a few times to make his program browse all images in a directory of the filename given as argument (see [\[1\]](https://github.com/muennich/sxiv/issues/352) and [\[2\]](https://github.com/muennich/sxiv/issues/105)). There are some forks that features the desired behaviour: [doronbehar's](https://github.com/doronbehar/sxiv), [qsmodo's](https://github.com/qsmodo/sxiv) and [sammoth's](https://github.com/sammoth/sxiv).

Alternatively, you can use the official version of [sxiv](https://archlinux.org/packages/?name=sxiv) and place [this script](https://github.com/ranger/ranger/blob/master/examples/rifle_sxiv.sh) in `/usr/local/bin` and call it like this:

```
$ scriptname a_single_image.jpg
```

As indicated in the comments of the script, it may be used to have this behavior when opening images from within [ranger](Ranger.md).

This shell script from [\[3\]](https://github.com/muennich/sxiv/issues/365) starts `sxiv` in thumbnail mode if and only if the passed file argument is a folder:

`~/bin/sxiv.sh`
```
#!/bin/sh

    if command -v sxiv >/dev/null 2>&1; then
      if [ -d "${@: -1}" ] || [ -h "${@: -1}" ]; then
        sxiv -t "$@"
      else
        sxiv    "$@"
      fi
    elif command -v feh >/dev/null 2>&1; then
      feh "$@"
    else
      echo "Please install SXIV or FEH!"
    fi
```

### Showing the image size in the status bar

Place the following executable script in `~/.config/sxiv/exec/image-info` and make sure that you have the [exiv2](https://archlinux.org/packages/?name=exiv2) package installed:

`~/.config/sxiv/exec/image-info`
```
#!/bin/sh

# Example for ~/.config/sxiv/exec/image-info
# Called by sxiv(1) whenever an image gets loaded,
# with the name of the image file as its first argument.
# The output is displayed in sxiv's status bar.

s=" | " # field separator

filename=$(basename "$1")
filesize=$(du -Hh "$1" | cut -f 1)

# The '[0]' stands for the first frame of a multi-frame file, e.g. gif.
geometry=$(identify -format '%wx%h' "$1[0]")

tags=$(exiv2 -q pr -pi "$1" | awk '$1~"Keywords" { printf("%s,", $4); }')
tags=${tags%,}

echo "${filesize}${s}${geometry}${tags:+$s}${tags}${s}${filename}"
```

## See also

- Arch Linux [forum thread](https://bbs.archlinux.org/viewtopic.php?id=112643).
- Sxiv for keyboard layout [bépo](https://en.wikipedia.org/wiki/Keyboard_layout#B.C3.89PO) (keyboard layout in the spirit of [Dvorak](https://en.wikipedia.org/wiki/Dvorak_Simplified_Keyboard) for French speakers) : [Sxiv bépo](https://bepo.fr/wiki/Vim#Visionneuse_d.27image_Sxiv).
