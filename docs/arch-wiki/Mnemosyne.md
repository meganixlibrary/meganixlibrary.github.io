---
title: "Mnemosyne"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Mnemosyne"
license: "GFDL-1.3-or-later"
categories: ["Applications"]
revision: 884039
updated: "2026-08-30"
---

# Mnemosyne

[Mnemosyne](https://mnemosyne-proj.org) is an open-source, cross-platform flashcard program that uses a [spaced repetition](https://en.wikipedia.org/wiki/Spaced_repetition) algorithm for maximizing learning efficiency.

It is inspired by the proprietary [SuperMemo](https://www.supermemo.com) and is comparable to [Anki](Anki.md), but with a stronger focus on a minimalist, distraction-free UI and simple but flexible work-flow.

Mnemosyne is written in Python 3 and uses the [Qt](Qt.md) toolkit.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [mnemosyne](https://aur.archlinux.org/packages/mnemosyne/) (AUR) package.

### Configuring

Most of the options in Mnemosyne are available directly in the user interface. A few infrequently-used options are accessible through a configuration file located at `~/.config/mnemosyne/config.py`.

#### Size of mathematical formulae

If you would like to decrease the rendering resolution of mathematical formulae (the default is 200 dpi, which is rather large on most screens) to better fit with normal text, open the file `~/.config/mnemosyne/config.py` and decrease the number following the `-D` option in the line that looks like:

`~/.config/mnemosyne/config.py`
```
dvipng = "dvipng -D 200 -T tight tmp.dvi"
```

## Other resources

The Mnemosyne website offers:

- [Official documentation](https://mnemosyne-proj.org/help/index.php).
- [User-contributed plugins](https://mnemosyne-proj.org/scripts-and-plugins).
- User-contributed sets of cards.

## See also

- [Anki](Anki.md) - another open-source flashcard program using spaced repetition.
