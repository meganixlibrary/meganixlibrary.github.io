---
title: "Konsole"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Konsole"
license: "GFDL-1.3-or-later"
categories: ["KDE", "Terminal emulators"]
revision: 888524
updated: "2026-10-22"
---

# Konsole

**Related articles**

- [KDE](KDE.md)
- [Yakuake](Yakuake.md)

[Konsole](https://apps.kde.org/en/konsole) is a terminal emulator for the KDE desktop.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [konsole](https://archlinux.org/packages/?name=konsole) package.

## Troubleshooting

### True-color programs do not display correctly

This is because by default, *konsole* does not set the right `TERM` [variable](Environment_variables.md). To set it, either edit your *konsole* profile or make a new one:

`~/.local/share/konsole/konsole.profile`
```
[General]
Name=konsole
Environment=TERM=konsole-direct,COLORTERM=truecolor
```

> **Note:** Some programs may not work correctly with `konsole-direct` as `TERM`. If so, use `konsole-256color` instead.

### Characters are not aligned / Characters change position when cursor moves

This is caused by the "Word mode" setting in [Complex Text Layout](https://docs.kde.org/stable_kf6/en/konsole/konsole/complex-text-rendering.html). In the word mode, text are aligned at word-level, so individual characters might not be aligned. You can disable word mode to make sure characters are aligned.

`~/.local/share/konsole/konsole.profile`
```
[Appearance]
WordMode=false
```

You may want to disable word mode for ASCII characters only but enable it for Brahmic scripts characters so that Brahmic words can be connected correctly. However, in this case, the issue may persist for these characters, i.e. the characters may change position when cursor moves.

`~/.local/share/konsole/konsole.profile`
```
[Appearance]
WordMode=true
WordModeAscii=false
WordModeBrahmic=true
```

### Unable to edit bookmarks

[Install](Help/Reading.md#installation-of-packages) the [keditbookmarks](https://archlinux.org/packages/?name=keditbookmarks) package.

## See also

- [Konsole on KDE UserBase Wiki](https://userbase.kde.org/Konsole)
