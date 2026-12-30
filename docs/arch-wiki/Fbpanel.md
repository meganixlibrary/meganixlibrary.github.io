---
title: "fbpanel"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Fbpanel"
license: "GFDL-1.3-or-later"
categories: ["Application launchers", "Eye candy", "System monitors"]
revision: 756120
updated: "2022-11-06"
---

# fbpanel

[fbpanel](https://aanatoly.github.io/fbpanel/) is a lightweight [NETWM](https://www.freedesktop.org/wiki/Specifications/wm-spec/) compliant desktop panel.

## Installing

[Install](Help/Reading.md#installation-of-packages) the [fbpanel](https://aur.archlinux.org/packages/fbpanel/) (AUR) package.

## Starting

If you want to start fbpanel with your X session, add the following line to your `~/.xinitrc` before the line where you start your window manager:

```
fbpanel &
```

## Configuration

You can find the configuration file in `~/.config/fbpanel`. If it does not exist, copy over the default configuration file:

```
$ mkdir ~/.config/fbpanel
$ cp /usr/share/fbpanel/default ~/.config/fbpanel
```

### wincmd plugin (show desktop button)

This plugin is enabled by default, but it might not show up because it cannot find an existing icon. In that case, change the icon path to one that points to an existing icon. You can also use an image as its icon. In that case, replace the `icon` key with `image`:

```
Plugin {
    type = wincmd
    config {
        image = ~/images/my_image.png
        tooltip = Left click to iconify all windows. Middle click to shade them.
    }
}
```
