---
title: "Kate"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Kate"
license: "GFDL-1.3-or-later"
categories: ["KDE", "Text editors"]
revision: 888155
updated: "2026-10-18"
---

# Kate

[Kate](https://en.wikipedia.org/wiki/Kate_%28text_editor%29) is a text editor for [KDE](KDE.md).

## Installation

[Install](Help/Reading.md#installation-of-packages) the [kate](https://archlinux.org/packages/?name=kate) package.

To get an integrated terminal install [konsole](https://archlinux.org/packages/?name=konsole). For the *git-blame* plugin, install [git](https://archlinux.org/packages/?name=git).

For additional programming language support, see [Language Server Protocol](Language_Server_Protocol.md). See [language checking](Language_checking.md) for installing additional dictionaries to check spellings. See [formatters](Formatter.md) which can be applied manually or on save.

## Configuration

Kate can open folders and if it detects a *.kateproject* JSON file it will load the configuration. See [\[1\]](https://invent.kde.org/utilities/kate/-/blob/master/addons/project/kateproject.example) for the documented format of this file.

This example will read all files tracked by [git](Git.md) and add support for [Make](List_of_applications/Utilities/development.md#build-automation) build system.

`.kateproject`
```
{
  "name": "Project",
  "files": [ { "git": 1 } ],
  "build": {
  "directory": ".",
    "build": "make all",
    "clean": "make clean"
  }
}
```

## See also

- [Official website](https://kate-editor.org/)
