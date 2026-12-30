---
title: "XDG Base Directory: Tools"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/XDG_Base_Directory#Tools"
license: "GFDL-1.3-or-later"
aliases: ["XDG Base Directory support"]
categories: ["Freedesktop.org", "Configuration files", "Development"]
revision: 888864
updated: "2026-10-27"
part_of: "XDG_Base_Directory.md"
---

# XDG Base Directory: Tools

The tool [xdg-ninja](https://aur.archlinux.org/packages/xdg-ninja/) (AUR) detects unwanted files/directories in `$HOME` which can be moved to XDG base directories. See [README](https://github.com/b3nj5m1n/xdg-ninja#xdg-ninja) for examples.

The tool [boxxy](https://archlinux.org/packages/?name=boxxy) can be used to wrap applications which do not respect the XDG base directories and redirect any unwanted files.

The tool [ephemeral](https://github.com/danisztls/ephemeral) can be used to link chromium/electron caches that normally live in `XDG_CONFIG_HOME` to locations in `XDG_CACHE_HOME`.
