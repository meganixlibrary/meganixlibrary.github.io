---
title: "badwolf"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Badwolf"
license: "GFDL-1.3-or-later"
categories: ["Web browser"]
revision: 857568
updated: "2025-12-20"
---

# badwolf

[Badwolf](https://hacktivis.me/projects/badwolf) is a minimal, privacy oriented, [WebKitGTK browser](List_of_applications/Internet.md) for Linux and BSD on x86(-64) and arm7&8 running on [X11](Xorg.md) and [Wayland](Wayland.md). Badwolf features toggles for JavaScript and image loading, a tabbed browsing experience in a mouse-driven user interface. It has a low memory footprint and small binary size.

## Installation

[Install](Help/Reading.md#installation-of-packages) [badwolf](https://aur.archlinux.org/packages/badwolf/) (AUR).

### Video streaming

For video streaming to work make sure to install [gst-plugins-good](https://archlinux.org/packages/?name=gst-plugins-good), [gst-plugins-bad](https://archlinux.org/packages/?name=gst-plugins-bad) and [gst-plugins-ugly](https://archlinux.org/packages/?name=gst-plugins-ugly).

> **Note:** Badwolf does not support DRM, so streaming websites that use it will not work.

## Configuration

### Interface

The interface can be modified using css located at `$XDG_DATA_HOME/badwolf/interface.css` for a per-user configuration or in `/usr/local/share/badwolf/interface.css` for a system-wide configuration. For a list if configurable properties see [the gtk manual](https://developer.gnome.org/gtk3/stable/chap-css-properties.html).

### Extensions

Badwolf does not support JavaScript user extensions, but it does support WebKit extensions such as [wyebadblock](https://github.com/jun7/wyebadblock).

### Keybindings

The default keybings can be changed in the `keybindings.c` file. Custom keybinds can also be added that run arbitrary C code.

### config.h

Certain properties can be changed in the `config.c` file. Further documentation can be found in the file itself.

### Homepage

The default homepage (for new tabs and fresh browser sessions) can be set in `uri.c`.

> **Note:** Remember to include the full URI for your homepage, including its scheme, e.g `https://` or `file://`.
