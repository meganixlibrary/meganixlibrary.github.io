---
title: "Notion-app"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Notion-app"
license: "GFDL-1.3-or-later"
categories: ["Note-taking software"]
revision: 825643
updated: "2025-01-21"
---

# Notion-app

> **Note:** Not to be confused with the window manager [Notion](Notion.md).

From [Wikipedia](https://en.wikipedia.org/wiki/Notion_%28productivity_software%29):

Notion is a note-taking software and project management software that is used for note-taking, task management, project management, knowledge management, and personal knowledge management. The app uses databases and markdown pages for use in personal and collaboration work.

## Installation

[Install](Help/Reading.md#installation-of-packages) [notion-app-electron](https://aur.archlinux.org/packages/notion-app-electron/) (AUR).

## Tips and tricks

### Reset local cache

The [official Notion wiki](https://www.notion.com/help/guides/category/wiki) provides a guide for Windows and Mac, but not for Linux since only the web browser version is provided and no native version.

If you have to reset the locally cached Notion data because of technical bugs, delete all the content of the `~/.config/Notion` folder. On next startup of Notion, you will have to log in again. The data will be fetched fresh from Notion servers.

## See also

- [The official website](https://www.notion.so/)
- [Wikipedia's page](https://en.wikipedia.org/wiki/Notion_%28productivity_software%29)
