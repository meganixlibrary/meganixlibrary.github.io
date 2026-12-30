---
title: "Zim"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Zim"
license: "GFDL-1.3-or-later"
categories: ["Note-taking software"]
revision: 874570
updated: "2026-05-15"
---

# Zim

From [Wikipedia](https://en.wikipedia.org/wiki/ZIM_%28file_format%29), ZIM is an open file format that stores wiki content for offline usage. It is also the name of a graphical text editor used to edit this format.

## Installation

- [zim](https://archlinux.org/packages/?name=zim): GUI editor
- [zim-git](https://aur.archlinux.org/packages/zim-git/) (AUR): latest developer git version.
- [Kiwix](https://en.wikipedia.org/wiki/Kiwix): offline ZIM viewer designed primarily for reading Wikis installed via [kiwix-desktop](https://archlinux.org/packages/?name=kiwix-desktop). The project includes mobile versions and an [online library](https://library.kiwix.org/) of free ZIM files.
- [Web archives](https://github.com/birros/web-archives)
- [goldendict-ng](https://aur.archlinux.org/packages/goldendict-ng/) (AUR): designed for dictionary use.

Console-based:

- [zim-tools](https://archlinux.org/packages/?name=zim-tools)
- [kiwix-tools](https://archlinux.org/packages/?name=kiwix-tools): CLI reading by server requests instead of downloading the whole ZIM database.

## Usage

Zim can be used to:

- Keep an archive of notes
- Take notes during meetings or lectures
- Organize task lists
- Draft blog entries and emails
- Do brainstorming

This [screencast](https://www.youtube.com/watch?v=yBZpWgzO9Ps) provides an overview about the basic functionality.

## Configuration

Zim uses the [XDG base directories](XDG_Base_Directory.md).

Besides the configuration there exist the wiki directories which are set up when a new wikis are created. Those folders store all wiki pages in plain txt format.

## Tips

Specific user tricks to accomplish tasks.

### Plugins

Zim provides a lot of useful plugins where many of them are not enabled by default. They can be found at *Edit > Preferences > Plugins*. That is, there is a plugin which provides a tray icon.

#### Spell checker

The requirements for the Spell Checker plugin are as follows: [gtkspell3](https://archlinux.org/packages/?name=gtkspell3) and [aspell-en](https://archlinux.org/packages/?name=aspell-en).

Change `aspell-en` to your desired language support. Now you can configure the Spell Checker and define the default language, like `en_GB`. If you do not want Zim to spell-check based on your system default language, go to *File > Properties > Spell Checker* and enter a language code such as `en_US` or `en_GB`.

#### Source View

The requirements for Source View are as follows: [gtksourceview3](https://archlinux.org/packages/?name=gtksourceview3)

## Troubleshooting

### Problems at launch

A common error is at start up resulting in a error message like the following [this thread](https://bbs.archlinux.org/viewtopic.php?id=120139):

```
UnboundLocalError: local variable 'i' referenced before assignment
```

It is often related to a problem with the file path of the wikis stored in `~/.config/zim/notebooks.list`. Try to delete or move this file and restart Zim.

### Error: Unable to find or create trash directory

This error message indicates that Zim is not able to find the trash directory as in [this thread](https://bbs.archlinux.org/viewtopic.php?id=126413). This occurs when the wiki is stored on a partition that does not have any trash directory under `/partition/.local/share/Trash`. Due to that one is not able to delete pages as Zim tries to move them to the trash. Solutions are either the creation of a trash directory or the installation of the developer snapshot instead of the stable version which permanently deletes a page if no trash directory can be found. Thus, the user does not receive this error message anymore.

## See also

- [Zim homepage](https://www.zim-wiki.org/)
- [Zim official manual](https://zim-wiki.org/manual/Start.html)
- [A short screencast](https://www.youtube.com/watch?v=yBZpWgzO9Ps)
- [Zim community documentation](https://github.com/jaap-karssenberg/zim-wiki/wiki)
- [Getting work done in Zim](https://www.glump.net/content/getting-work-done-in-zim/getting-work-done-in-zim.html)
- [Zim content pulled from various Wikis](https://wiki.kiwix.org/wiki/Content_in_all_languages)
