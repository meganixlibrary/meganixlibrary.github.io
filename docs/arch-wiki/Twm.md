---
title: "twm"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Twm"
license: "GFDL-1.3-or-later"
categories: ["Stacking window managers"]
revision: 860162
updated: "2026-01-04"
---

# twm

**Related articles**

- [Window manager](Window_manager.md)

twm (initially for *Tom's Window Manager* and now *Tab Window Manager*) is a window manager for [Xorg](Xorg.md). It is a small program, being built against Xlib rather than using a widget library, and as such, it is very light on system resources. Though simple, it is highly configurable; fonts, colours, border widths, title bar buttons, etc. can all be set by the user.

twm was written by Tom LaStrange, a developer who was frustrated by the limitations of [uwm (Ultrix Window Manager)](https://en.wikipedia.org/wiki/UWM_%28computing%29), the [only window manager around](https://web.archive.org/web/20190306145723/http://www.linuxplanet.com/linuxplanet/reports/3000/2/) when X11 was first released: twm supplanted uwm as the default window manager supplied with X11 from the X11R4 release in 1989. [\[1\]](https://www.x.org/wiki/UserDocumentation/GettingStarted/)

## Installation

twm is [installed](Help/Reading.md#installation-of-packages) through the [xorg-twm](https://archlinux.org/packages/?name=xorg-twm) package.

## Starting

Run `twm` with [xinit](Xinit.md).

> **Note:** On startup there is only a black screen. Try to move your mouse and left click to get a twm menu to make sure that twm actually works.

You can also start twm with a display manager. The `twm.desktop` file does not exist so we have to create it at `/usr/share/xsessions/`. In the newly created `/usr/share/xsessions/twm.desktop` file, copy and paste:

`/usr/share/xsessions/twm.desktop`
```
[Desktop Entry]
Name=twm
Comment=xorg-twm
TryExec=twm
Exec=twm
Type=Application
```

## Configuration

By default, twm looks very dated and unintuitive. By creating the file `~/.twmrc`, you can customize twm to make it more friendly.

[twm(1)](https://man.archlinux.org/man/twm.1) gives full details of the commands which can be used in your `~/.twmrc` file.

### .twmrc examples

Many `~/.twmrc` files have been posted online. Some examples include:

- [Sample .twmrc file](https://web.archive.org/web/20080926032120/http://physics.wm.edu/unix_intro/loginmht/twmrc.html) (*Physics Department Unix Login Mini-Howto, W&M University* through Wayback Machine)
- [sample twmrc files](https://opensource.apple.com/source/X11/X11-0.46.4/xc/programs/twm/sample-twmrc/) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2024-11-06—HTTP 404\] (*Apple Open Source/X11/X11-0.46.4*)
- [system.twmrc](https://opensource.apple.com/source/X11/X11-0.46.4/xc/programs/twm/system.twmrc.auto.html) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2024-11-06—HTTP 404\] (*Apple Open Source/X11/X11-0.46.4*)
- [twm configs - 1](http://www.custompc.plus.com/twm/configs/) (*custompc.plus.com*)
- [twm configs - 2](http://www.custompc.plus.com/twm2/config/) (*custompc.plus.com*)

A [Google search for "twmrc"](https://www.google.com/search?q=twmrc) can also be used to find new ideas.

## Tips and tricks

### Patched version

There is a patched version, not in the repositories, with updated features such as transparency. A description and build script is available on the [xorg mailing list](https://lists.x.org/archives/xorg/2010-January/048401.html). It can be tried out by installing [xcompmgr](Xcompmgr.md), running the build script, putting the resulting `twm` and `dot.twmrc` files in a convenient directory, and editing the `~/.xinitrc` file so that the last two lines are

```
xcompmgr -o 0.3  -c -r 8 -t -10 -l -12 &
/path-to-directory/twm -visual TrueColor -depth 32 -f /path-to-directory/dot.twmrc
```

## Troubleshooting

### Oversized window titles and menus

You might find that titlebars and menu entries in TWM are extremely large - twice the size that one might typically expect. This is a [locale](Locale.md) issue with TWM that occurs when a `UTF-8` locale is used. Setting the locale to `C` fixes the issue. See [\[2\]](https://forums.gentoo.org/viewtopic-t-530562-start-0.html).

## See also

- [Graham's TWM Page!](https://www.cpcnw.co.uk/twm/twmrc.htm)
- [Graham's TWM Page 2](https://www.cpcnw.co.uk/twm2/Grahams_TWM_page2.html)
- [TWM -- Revised Edition -- Again](https://lists.x.org/archives/xorg/2010-January/048401.html)
- [twm(1)](https://man.archlinux.org/man/twm.1) man page
- [twm official Gitlab](https://gitlab.freedesktop.org/xorg/app/twm)
- [twm on Wikipedia](https://en.wikipedia.org/wiki/twm)
- [X Window System User's Guide - Ch. 3 Using the twm Window Manager](https://www.oreilly.com/library/view/x-window-system/9780937175149/Chapter03.html)
- [X Window System User's Guide - Ch. 10 Customizing the twm Window Manager](https://www.oreilly.com/library/view/x-window-system/9780937175149/Chapter10.html)
