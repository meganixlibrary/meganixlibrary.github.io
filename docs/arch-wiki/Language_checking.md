---
title: "Language checking"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Language_checking"
license: "GFDL-1.3-or-later"
aliases: ["Spell checker"]
categories: ["Applications", "Lists of software"]
revision: 888318
updated: "2026-10-19"
---

# Language checking

This article covers [spell checking](https://en.wikipedia.org/wiki/Spell_checker) and [grammar checking](https://en.wikipedia.org/wiki/Grammar_checker) software.

Except for special cases, all spell checkers have in common that they consist of two parts: the logic unit and the dictionary. Make sure to install both.

## Spell checkers

- **[GNU Aspell](https://en.wikipedia.org/wiki/GNU_Aspell)** — Spell checker designed to eventually replace [ispell](https://archlinux.org/packages/?name=ispell), see also [aspell(1)](https://man.archlinux.org/man/aspell.1) and the [info document](http://aspell.net/man-html/index.html).
  <http://aspell.net/> || [aspell](https://archlinux.org/packages/?name=aspell), [dictionaries](https://archlinux.org/packages/?q=aspell-), [dictionaries in AUR](https://aur.archlinux.org/packages/?SeB=n&K=aspell-)

- **[Hunspell](https://en.wikipedia.org/wiki/Hunspell)** — Spell checker and morphological analyzer library and program, see also [hunspell(1)](https://man.archlinux.org/man/hunspell.1).
  <https://hunspell.github.io/> || [hunspell](https://archlinux.org/packages/?name=hunspell), [dictionaries in the official repositories](https://archlinux.org/packages/?q=hunspell-), [dictionaries in AUR](https://aur.archlinux.org/packages/?SeB=n&K=hunspell-)

- **[Ispell](https://en.wikipedia.org/wiki/Ispell)** — Interactive spell-checking program for Unix, see also [ispell(1)](https://man.archlinux.org/man/ispell.1).
  <https://www.cs.hmc.edu/~geoff/ispell.html> || [ispell](https://archlinux.org/packages/?name=ispell)

- **Nuspell** — Spell checker library and program designed as a modern alternative to hunspell, see also [nuspell(1)](https://man.archlinux.org/man/nuspell.1).
  <https://nuspell.github.io/> || [nuspell](https://archlinux.org/packages/?name=nuspell), supports hunspell dictionaries

### Language-specific

- **Hspell** — Hebrew spell-checker
  <http://www.ivrix.org.il/projects/spell-checker/> \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2025-08-15—HTTP 404\] || [hspell](https://archlinux.org/packages/?name=hspell)

- **Voikko** — Finnish spelling and grammar checker, hyphenator and collection of related linguistic data
  <https://voikko.sourceforge.net> || [libvoikko](https://archlinux.org/packages/?name=libvoikko)

### Enchant

[Enchant](https://en.wikipedia.org/wiki/Enchant_%28software%29) is a wrapper library for generic spell checking, developed as part of [AbiWord](AbiWord.md), supporting all above spell checkers apart from Ispell.

Enchant is available as the [enchant](https://archlinux.org/packages/?name=enchant) package. For its usage and ordering file, see [enchant-2(1)](https://man.archlinux.org/man/enchant-2.1).

Enchant is used by many applications through the following [GTK](GTK.md) libraries:

- **gspell** — Flexible API to implement spell checking in GTK applications.
  <https://wiki.gnome.org/Projects/gspell> || [gspell](https://archlinux.org/packages/?name=gspell)

- **GtkSpell** — Provides word-processor-style highlighting and replacement of misspelled words in a GtkTextView widget.
  <https://gtkspell.sourceforge.net/> || [gtkspell](https://aur.archlinux.org/packages/gtkspell/) (AUR), [gtkspell3](https://archlinux.org/packages/?name=gtkspell3)

### Applications

[Firefox](Firefox.md), [Thunderbird](Thunderbird.md), [Chromium](Chromium.md) and [LibreOffice](LibreOffice.md) can all use system-wide installed Hunspell dictionaries as well as dictionaries/other spell checkers installed through their own extension systems. See the following sections:

- [Firefox#Spell checking](Firefox/configuration.md#spell-checking)
- [Thunderbird#Spell checking](Thunderbird.md#spell-checking)
- [LibreOffice#Spell checking](LibreOffice.md#spell-checking)
- [AbiWord](AbiWord.md) and [Gedit](GNOME/Gedit.md) use Enchant.
- [calligra](https://archlinux.org/packages/?name=calligra) spellchecking requires [aspell](https://archlinux.org/packages/?name=aspell)

## Grammar checkers

- **[LanguageTool](LanguageTool.md)** — Open source language checker, written in [Java](Java.md).
  <https://www.languagetool.org> || [languagetool](https://archlinux.org/packages/?name=languagetool)

- **Style and Diction** — Diction identifies wordy and commonly misused phrases. Style analyses surface characteristics of a document.
  <https://www.gnu.org/software/diction/> || [diction](https://aur.archlinux.org/packages/diction/) (AUR)

- **TeXtidote** — Language checker for LaTeX documents, relies on LanguageTool.
  <https://sylvainhalle.github.io/textidote/> || [textidote-bin](https://aur.archlinux.org/packages/textidote-bin/) (AUR)

### Applications

[Firefox](Firefox.md), [Thunderbird](Thunderbird.md), [Chromium](Chromium.md) and [LibreOffice](LibreOffice.md) all support grammar checking only through extensions. For LibreOffice, see [LibreOffice#Grammar checking with LanguageTool](LibreOffice.md#grammar-checking-with-languagetool).

[AbiWord](AbiWord.md) has a built-in grammar checker, see [AbiWord#Grammar checking](AbiWord.md#grammar-checking).
