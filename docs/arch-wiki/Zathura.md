---
title: "zathura"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Zathura"
license: "GFDL-1.3-or-later"
categories: ["Office"]
revision: 860690
updated: "2026-01-10"
---

# zathura

[zathura](https://pwmt.org/projects/zathura/) is a customizable document viewer with [vi](Vi.md)-like keybindings. It provides a minimalistic and space-saving interface. Users interact with *zathura* primarily with the keyboard. Different file formats are supported through plugins. Support is available for [PDF, PS, DjVu](PDF,_PS_and_DjVu.md) and [comic book](https://en.wikipedia.org/wiki/Comic_book_archive) files.

See [zathura(1)](https://man.archlinux.org/man/zathura.1) for more information.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [zathura](https://archlinux.org/packages/?name=zathura) package along with the desired optional dependencies:

- [zathura-cb](https://archlinux.org/packages/?name=zathura-cb) — Comic book support
- [zathura-djvu](https://archlinux.org/packages/?name=zathura-djvu) — DjVu support
- [zathura-pdf-mupdf](https://archlinux.org/packages/?name=zathura-pdf-mupdf) — EPUB, PDF and XPS support based on [MuPDF](MuPDF.md)
- [zathura-pdf-poppler](https://archlinux.org/packages/?name=zathura-pdf-poppler) — PDF support based on [Poppler](https://en.wikipedia.org/wiki/Poppler_%28software%29)
- [zathura-ps](https://archlinux.org/packages/?name=zathura-ps) — PostScript support

## Configuration

See [zathurarc(5)](https://man.archlinux.org/man/zathurarc.5) for more information.

### Enable copy to clipboard

`~/.config/zathura/zathurarc`
```
set selection-clipboard clipboard
```

### Make zathura the default pdf viewer

Ensures, for example, that [xdg-open(1)](https://man.archlinux.org/man/xdg-open.1) will open pdf files with *zathura*.

First, ensure a [desktop entry](Desktop_entries.md) for *zathura* exists at `/usr/share/applications/org.pwmt.zathura.desktop`. If it does not, download the desktop entry from the [zathura repo](https://github.com/pwmt/zathura/blob/develop/data/org.pwmt.zathura.desktop.in) to `/usr/share/applications/org.pwmt.zathura.desktop`.

Then, set *zathura* as default using [xdg-mime(1)](https://man.archlinux.org/man/xdg-mime.1)

```
$ xdg-mime default org.pwmt.zathura.desktop application/pdf
```

### Emacs keymap

*zathura* uses [Vi](Vi.md)-like keybindings by default. [Emacs](Emacs.md)-like keybindings can be configured separately. An example can be found [here](https://web.archive.org/web/20220815064614/https://gist.github.com/ne9z/8778d614b90b85dfe8f6b698ad758f36).

## Usage

Commands may be entered directly into *zathura* by pressing `:`, just like in [vi](Vi.md).

*zathura* automatically reloads documents. When working in compiled documents such as those written in [LaTeX](TeX_Live.md), *zathura* will refresh the output whenever compilation takes place. *zathura* has the option of enabling inverse search (using [SyncTeX](https://github.com/jlaurens/synctex)).

*zathura* can adjust the document to page-fit (`a`) or to fit width (`s`), and it can rotate pages (`r`). It can view pages side-by-side (`d`) and has a fullscreen mode. Pages can also be recolored to have a black background and white foreground (`C-r`). Most of *vi'*s movement/scrolling commands are supported.

Links can be followed by clicking them. Additionally, one can press `f` to highlight all links on the page and assign them a number, typing the number of the link and pressing enter will then jump to the link's location. If `F` is used, only the location of the link will be shown in the status bar.

*zathura* can search for text and copy text to the primary [X](Xorg.md) selection. It supports bookmarks and can open password-encrypted files.

*zathura* has the ability to execute external shell commands. It can be opened in tabs using [tabbed](https://tools.suckless.org/tabbed/).

*zathura* provides an optional sandbox mode by using seccomp filter to provide a hardened runtime environment, see [#Sandbox](Zathura.md#sandbox).

### Page number offset

Many editions of printed books only start counting page numbering at the beginning of the text. However, *zathura* counts all pages of the PDF, including pages some editions do not: the front cover, edition notice, the initial couple of blank pages, etc. For this reason, *zathura'*s page numbering is sometimes misaligned with the edition, which makes it a hassle to follow page numbers used by the table of contents, or citations.

The command `:offset <number>` will make *zathura* take into account an offset when jumping to a page number (by typing `<number>G`, the command `:<number>` will not mind the offset [\[1\]](https://github.com/pwmt/zathura/issues/120)). *For example*, a given book begins counting its pages on the PDF's 17th page (so on page 17, the index is 1; on 18 it is 2, and so on). On setting `:offset 16`, `245G` will jump to the 261st page of the PDF rather than the 245th.

### Sandbox

*zathura* comes with an additional *zathura-sandbox* binary that provides a secure runtime environment by using seccomp filter and landlock. This sandboxed version of *zathura* runs without network access, with read only filesystem permissions and a severely limited number of permitted system calls, reducing the kernel attack surface significantly.

Some features are disabled when using *zathura-sandbox*, such as writing files, printing and bookmarks.

### Read Microsoft Office/LibreOffice documents within zathura

The [zaread-git](https://aur.archlinux.org/packages/zaread-git/) (AUR) script allows for opening Microsoft Office/[LibreOffice](LibreOffice.md) documents with *zathura*.

To use it, run

```
$ zaread /path/to/document.docx
```

## Troubleshooting

### Low font rendering quality

- Try to change the backend from [zathura-pdf-poppler](https://archlinux.org/packages/?name=zathura-pdf-poppler) to [zathura-pdf-mupdf](https://archlinux.org/packages/?name=zathura-pdf-mupdf).
- Try to use [PDF.js](https://github.com/mozilla/pdf.js) instead.

### High memory usage with Poppler

According to the [issue](https://github.com/pwmt/zathura/issues/132), switching from [zathura-pdf-poppler](https://archlinux.org/packages/?name=zathura-pdf-poppler) to [zathura-pdf-mupdf](https://archlinux.org/packages/?name=zathura-pdf-mupdf) might solve the problem. However, if you are searching in a large document, a lot of memory will [still be used](https://zathura.pwmt.narkive.com/Tly3Pvcm/zathura-memory-usage#post5).
