---
title: "Per-application transparency"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Per-application_transparency"
license: "GFDL-1.3-or-later"
categories: ["Eye candy"]
revision: 802395
updated: "2024-03-06"
---

# Per-application transparency

Following the [xterm automatic transparency guide](Xterm.md#automatic-transparency), it is possible to get per application window transparency with just [xcompmgr](https://archlinux.org/packages/?name=xcompmgr), *or any other compositor*, and either [transset-df](https://aur.archlinux.org/packages/transset-df/) (AUR) or [xorg-transset](https://aur.archlinux.org/packages/xorg-transset/) (AUR). Just replace *xterm* with your program name and *transset-df* with your transset selection:

```
xterm & sleep .8s && transset-df -a
```

For [Openbox](Openbox.md) key/mousebindings, use this inside your `rc.xml`:

```
<execute>sh -c 'xterm & sleep .8s && transset-df -a'</execute>
```

This article details how to achieve transparency *automatically* on an application-by-application basis.

While transparency assuredly makes your desktop look a little nicer, it has some practical usages as well. Specifically, with terminals and text editors. It can be useful to overlay them with some transparency when copying pieces of code, or reading from a manual. However, it can be distracting for use with things like a browser or an image viewer.

Usually, the case is that you can either make all windows transparent with xcompmgr, or make some special windows transparent for applications that support it natively (i.e., urxvt). There have also been numerous [tutorials](https://urukrama.wordpress.com/openbox-guide/#Transparency) on how to use transset-df to set transparency on individual windows, however, this requires that you manually set the transparency for each window that opens.

Adding [devilspie](https://web.archive.org/web/20160729191707/http://www.burtonini.com/blog/computers/devilspie) to the mix however, will allow you to achieve per application transparency automatically.

## Installation

Firstly, you will need to make sure that [xcompmgr](https://archlinux.org/packages/?name=xcompmgr), [transset-df](https://aur.archlinux.org/packages/transset-df/) (AUR), and [devilspie](https://archlinux.org/packages/?name=devilspie) are installed. Once installed, run *xcompmgr* (if you do not already have it running):

```
$ xcompmgr &
```

> **Note:** You do not need to pass any arguments to it, but if you would like some other effects, check out the [Xcompmgr](Xcompmgr.md) page. Alternatively, [other compositors](Xorg.md#list-of-composite-managers) are available. [transset-df](https://aur.archlinux.org/packages/transset-df/) (AUR) may also be replaced with [xorg-transset](https://aur.archlinux.org/packages/xorg-transset/) (AUR).

## Configuration

Now that what you need is installed, we need to configure devilspie. Essentially, devilspie acts as a window matching utility. It runs as a daemon, and allows you to specify rules to match certain windows, which then provides the functionality to execute some command (usually pertaining to that window), much like Openbox's rc.xml, however, Openbox alone does not give us the power that we need in this case.

First, create an opacity.ds file in `~/.devilspie` (create that directory if it does not already exist):

```
$ mkdir -p ~/.devilspie
$ cd ~/.devilspie
$ touch opacity.ds
```

Now put something like the following in your opacity.ds file:

```
( if
( contains ( window_class ) "Gvim" )
( begin
( spawn_async (str "transset-df -i " (window_xid) " 0.85" ))
)
)
```

As you can see, the rule checks to see if the *window_class* contains the string "Gvim." If it does, it executes a command using the transset-df utility to lower the opacity to 0.85. (Any value from 0 to 1 is valid- with the former being completely transparent, and the latter being completely opaque.) The key here is the availability of the *window_xid* variable, and thus, the power of devilspie in this example.

### Finding the window

The other trick here is knowing how to match the desired window. Sometimes you might want to use *application_name* instead of matching against *window_class*. It all depends on how devilspie reads the window information. To see how to identify your window, run this in a terminal:

```
$ devilspie -a
```

And then *start* your desired application. The terminal should output some identification details that you can use in your opacity.ds file. Alternatively, you could use xprop.

### Matching different applications

While this will simply make GVim transparent, you might want to do this with more than one application. Here is an example configuration that makes all GVim, Mirage, and Chromium windows transparent. (Adding more windows should be apparent from this example.)

```
( if
( or
( contains ( window_class ) "Gvim" )
( contains ( application_name ) "mirage" )
( contains ( application_name ) "chrome" )
)
( begin
( spawn_async (str "transset-df -i " (window_xid) " 0.85" ))
)
)
```

### In the background

In some instances, setting an application (in particular a terminal) as a transparent window in the background is desired.

To obtain this effect, [add](Help/Reading.md#append-add-create-edit) to your configuration:

`~/.devilspie/opacity.ds`
```
...
(begin
(stick)
(below)
(undecorate)
(skip_pager)
(skip_tasklist)
(wintype "dock")
...
```

Optionally, specific per-application settings — like hiding menu bars or defining a specific geometry — will have to be specified either through the application configuration, or added with devilspie's geometry symbol.

## Starting with X

Simply place the following in your X startup script (i.e., `~/.xinitrc`) to have per application window transparency load:

```
xcompmgr &
devilspie -a &
```

## Advanced configuration

[Comprehensive documentation of the devilspie configuration file](https://web.archive.org/web/20160304040823/http://foosel.org/linux/devilspie).

Alternatively, [gdevilspie](https://aur.archlinux.org/packages/gdevilspie/) (AUR) is a GUI configuration editor for [devilspie](https://archlinux.org/packages/?name=devilspie).
