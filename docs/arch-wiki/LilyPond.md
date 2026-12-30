---
title: "LilyPond"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/LilyPond"
license: "GFDL-1.3-or-later"
categories: ["Music"]
revision: 760918
updated: "2022-12-16"
---

# LilyPond

[LilyPond](https://lilypond.org/) is a free score writing application. Its input is a plain text file in the LilyPond music writing format, and its output is in either PostScript or PDF.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [lilypond](https://archlinux.org/packages/?name=lilypond) package.

### Front-ends

- **[Denemo](https://en.wikipedia.org/wiki/Denemo)** — Supports keyboard, MIDI and acoustic input, written in C.
  <http://denemo.org/> || [denemo](https://aur.archlinux.org/packages/denemo/) (AUR)

- **[Frescobaldi](https://en.wikipedia.org/wiki/Frescobaldi_%28software%29)** — Provides music view with two-way point & click, MIDI capturing and playback, written in Python with PyQt.
  <https://www.frescobaldi.org/index.html> || [frescobaldi](https://archlinux.org/packages/?name=frescobaldi)

## Usage

Create a test file like:

`test.ly`
```
{
 c' e' g' e'
}
```

To compile it, use:

```
$ lilypond test.ly
```

It will create `test.pdf` and `test.ps` files that contain your score.

LilyPond provides [musicxml2ly(1)](https://man.archlinux.org/man/musicxml2ly.1) to convert [MusicXML](https://en.wikipedia.org/wiki/MusicXML) to the LilyPond format.

For more information, see `info lilypond`, [lilypond(1)](https://man.archlinux.org/man/lilypond.1) and the [documentation](https://lilypond.org/manuals.html).

## Text editor support

LilyPond comes with modes for [Emacs](Emacs.md) and [Vim](Vim.md), see the [documentation](https://lilypond.org/doc/Documentation/usage/text-editor-support).

For Vim see the filetype plugin `/usr/share/vim/vimfiles/ftplugin/lilypond.vim` for the available key mappings.

### Emacs lilypond-mode

[lilypond](https://archlinux.org/packages/?name=lilypond) package installs some [Emacs](Emacs.md) files including `/usr/share/emacs/site-lisp/lilypond-mode.el`.

To use `lilypond-mode`, firstly `M-x load-library <RET> lilypond-mode <RET>` then again `M-x lilypond-mode <RET>`.

### NeoVim

[nvim-lilypond-suite](https://github.com/martineausimon/nvim-lilypond-suite) is a plugin for writing LilyPond scores with asynchronous make, midi/MP3 player, "hyphenation" function for lyrics, fast syntax highlighting... This repository also contains an ftplugin for [LaTeX](TeX_Live.md) files which allows embedded LilyPond syntax highlighting, and makeprg which support `lilypond-book` or [lyluatex-git](https://aur.archlinux.org/packages/lyluatex-git/) (AUR) package out of the box.

## See also

- [Wikipedia:LilyPond](https://en.wikipedia.org/wiki/LilyPond)
- [List of applications/Multimedia#Scorewriters](List_of_applications/Multimedia/audio/scorewriters.md)
