---
title: "Notion"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Notion"
license: "GFDL-1.3-or-later"
categories: ["Tiling window managers"]
revision: 791273
updated: "2023-10-28"
---

# Notion

**Related articles**

- [Window manager](Window_manager.md)

> **This article or section is out of date.** **Reason:** Looking at the list of files provided by [notion](https://archlinux.org/packages/?name=notion), the `/usr/share/xsessions/notion.desktop` is provided. The keys mentioned in [#Usage](Notion.md#usage) look like they have changed (according to the man page and [getting started tour](https://notionwm.net/tour.html)) (Discuss in [Talk:Notion](https://wiki.archlinux.org/title/Talk:Notion))

> **Note:** Not to be confused with the note-taking application [Notion-app](Notion-app.md).

[Notion](https://notionwm.net/) is a tiling, tabbed [window manager](Window_manager.md) for X.

## Installation

[Install](Help/Reading.md#installation-of-packages) [notion](https://archlinux.org/packages/?name=notion).

## Starting

Run `notion` with [xinit](Xinit.md).

### With a display manager

To start/select Notion with a [display manager](Display_manager.md), a standard .desktop file can be created in the `/usr/share/xsessions/` directory. An example `notion.desktop` file can be found below:

```
[Desktop Entry]
Name=Notion
Comment=This session logs you into Notion
Exec=/usr/bin/notion
TryExec=/usr/bin/notion
Icon=
Type=XSession
```

See the [display manager](Display_manager.md) article for more details.

## Usage

You can view Notion's man page during use with the F1 key and pressing the return key, this will tell you the default key bindings for Notion. You can also access the man page for other programs this way by pressing F1, typing in the program's name and pressing return. Besides the manual there is also a [getting started tour](https://notionwm.net/tour.html) available for a quick overview of Notion.

## Configuration

Notion can be configured using Lua. To get started, copy `/etc/notion/cfg_notion.lua` to `~/.notion`. For more information, read [Configuring and Extending Notion using Lua](https://raboof.github.io/notion-doc/notionconf/).

## See also

- <https://notionwm.net/> - Notion website
- <https://raboof.github.io/notion-doc/notionconf/> - Configuring and Extending Notion using Lua
- <https://github.com/raboof/notion/> - Notion GitHub
