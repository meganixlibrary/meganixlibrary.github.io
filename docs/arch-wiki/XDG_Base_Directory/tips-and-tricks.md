---
title: "XDG Base Directory: Tips and tricks"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/XDG_Base_Directory#Tips_and_tricks"
license: "GFDL-1.3-or-later"
aliases: ["XDG Base Directory support"]
categories: ["Freedesktop.org", "Configuration files", "Development"]
revision: 888864
updated: "2026-10-27"
part_of: "XDG_Base_Directory.md"
---

# XDG Base Directory: Tips and tricks

## Hiding unwanted directories

For directories which cannot be relocated, some desktop environments such as [KDE](../KDE.md) allow you to hide them:

```
$ echo path >> ~/.hidden
```

*path* is the path of the file/directory, relative to the parent directory of `.hidden`.
