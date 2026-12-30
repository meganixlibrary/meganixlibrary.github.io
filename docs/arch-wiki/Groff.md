---
title: "Groff"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Groff"
license: "GFDL-1.3-or-later"
categories: ["Applications"]
revision: 880070
updated: "2026-06-24"
---

# Groff

**Related articles**

- [Man page](Man_page.md)

According to [Wikipedia](https://en.wikipedia.org/wiki/Groff_%28software%29):

**Groff (GNU troff)** is a typesetting system that reads plain text mixed with formatting commands and produces formatted output.

Output may be [PostScript](PDF,_PS_and_DjVu.md) or PDF, html, or ASCII/UTF8 for display at the terminal. Formatting commands may be either low-level typesetting requests (“primitives”) or macros from a supplied set. Users may also write their own macros. All three may be combined. Using groff may be a solid alternative to [TeX Live](TeX_Live.md) due to small size and native language.

## Installation

You may find [groff](https://archlinux.org/packages/?name=groff) already installed on your system as it is a dependency of the [base-devel](https://archlinux.org/packages/?name=base-devel) package. Otherwise [install](Help/Reading.md#installation-of-packages) it as usual.

### Package documentation

Detailed documentation and usage examples are available in [groff(1)](https://man.archlinux.org/man/groff.1) or its [Info](GNU.md#texinfo) document *groff*.

You can also access the documentation at <https://www.gnu.org/software/groff/groff.html#documentation>.

## Usage

Groff is a powerful and yet lightweight easy to use system.

You can see [an example](https://www.troff.org/TheGroffFriendsHowto.pdf) of document created with `-me` macros, however, groff has several built-in macros as well.

You may be interested in using `ms` for not complicated tasks or `mom` to produce scientific papers. See [groff_ms(7)](https://man.archlinux.org/man/groff_ms.7) and [groff_mom(7)](https://man.archlinux.org/man/groff_mom.7).

See the following resources for feature information:

- [The Groff and Friends HOWTO](https://www.troff.org/TheGroffFriendsHowto.pdf)
- [Creating Documents in Groff or LaTeX](https://etutorials.org/Linux+systems/red+hat+linux+bible+fedora+enterprise+edition/Part+II+Using+Red+Hat+Linux/Chapter+6+Publishing+with+Red+Hat+Linux/Creating+Documents+in+Groff+or+LaTeX/) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2026-6-25—HTTP 404\]
- [Mom macros examples](https://www.schaffter.ca/mom/mom-04.html#examples)

## Tips and tricks

### Adding support for cyrillic fonts

If you see inappropriate symbols when outputting documents with cyrillic fonts to ps or pdf, take the following steps:

- Download type1 fonts with cyrillic support (for example from [gs-type1_koi8_fonts.tgz](http://www.eunet.lv/library/koi/CYRILLIC/gsruss.txt) Arial, Times, Courier)
- Place your cyrillic type1 fonts into `/usr/share/fonts/gsfonts` — this is default folder for ghostscript to find fonts
- Create a copy of the original file before changing it:

```
 cd /usr/share/ghostscript/YOUR_VERSION/Resource/Init/
 cp Fontmap.GS Fontmap.GS.backup
```

- Change ghostscript fontmap file to associate default fonts with cyrillic ones, using '%' to comment lines with default associations. [Add](Help/Reading.md#append-add-create-edit) new aliases, as follows:

`/usr/share/ghostscript/YOUR_VERSION/Resource/Init/Fontmap.GS`
```
%/Times-Roman /NimbusRoman-Regular ;
 /Times-Roman  /TimesNRCyrMT ;
 /TimesNRCyrMT (times8.pfb) ;
```

Where '(times8.pfb)' is a name of your copied type1 font.

- From now on you can prepend your default groff command with [iconv](Core_utilities.md#nonessentials) prefix to print cyrillic symbols in ps files:

```
$ iconv -f utf-8 -t koi8-r test.ms | groff -ms -Tps > test.ps && ps2pdf test.ps test.pdf
```

### Correctly display Polish diacritics

To display Polish diacritics:

```
$ groff -Kutf8 -Tdvi -mec -ms test.ms > test.dvi
$ dvipdfm -cz 9 test.dvi
```

## See also

- [Groff parser and template engines for Rails](https://github.com/guillermo/groff)
- [Mom macros](https://pipeline.lbl.gov/code/3rd_party/licenses.win/groff/1.19.2/html/mom/toc.html)
- [Mom macros full manual](https://tools.ietf.org/doc/groff/html/mom/toc.html)
