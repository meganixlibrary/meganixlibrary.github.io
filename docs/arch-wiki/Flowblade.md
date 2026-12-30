---
title: "Flowblade"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Flowblade"
license: "GFDL-1.3-or-later"
categories: ["Video"]
revision: 880218
updated: "2026-06-27"
---

# Flowblade

> **This article or section is a candidate for merging with [List of applications/Multimedia#Video editors](List_of_applications/Multimedia/video.md#video-editors).** **Notes:** Too short, the GDK_BACKEND stuff is already [documented upstream](https://github.com/jliljebl/flowblade/blob/e81e7248b536e46acc89091f577011a547be1945/flowblade-trunk/docs/FAQ.md?plain=1#L45) while the package name is already present in the target page. (Discuss in [Talk:Flowblade](https://wiki.archlinux.org/title/Talk:Flowblade))

[Flowblade](https://jliljebl.github.io/flowblade/) is a multitrack non-linear video editor released under GPL3 license.

Flowblade supports all media that can be accessed in a Linux system when the FFMPEG library is working as the backend. The typical startup message reports 146 formats, 78 video codecs and 58 audio available codecs.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [flowblade](https://archlinux.org/packages/?name=flowblade) package.

Additionally, more installation options, such as [Flatpak](Flatpak.md) and a development version can be found from Flowblade's [download page](https://jliljebl.github.io/flowblade/download.html)

> **Note:** If using [Wayland](Wayland.md), prefix `GDK_BACKEND=x11`. If Flowblade fails to initialize video output or crashes during startup, it may also be necessary to set `SDL_VIDEODRIVER=x11` and run Flowblade as `GDK_BACKEND=x11 SDL_VIDEODRIVER=x11 flowblade`.
