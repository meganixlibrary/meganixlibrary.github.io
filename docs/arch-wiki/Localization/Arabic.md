---
title: "Localization/Arabic"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Localization/Arabic"
license: "GFDL-1.3-or-later"
categories: ["Localization"]
revision: 883181
updated: "2026-08-12"
---

# Localization/Arabic

This article describes how to set up Arabic language environment.

## Applications

- [Locale](../Locale.md) article explains how to set up system or user locale.
- [Bidirectional text](../Bidirectional_text.md) article lists Bidi support status in applications.
- [Keyboard layout](../Xorg/Keyboard_configuration.md#frequently-used-xkb-options): set it by `setxkbmap ara,us`. Check the article for more info.
- [Ayaspell](https://github.com/linuxscout/ayaspell) offers spellchecking extensions. Can be installed system-wide by [hunspell-ar](https://aur.archlinux.org/packages/hunspell-ar/) (AUR).
- [Aspell](../Language_checking.md#spell-checkers): install [aspell-ar](https://aur.archlinux.org/packages/aspell-ar/) (AUR)
- [Dict](../Dictd.md): For Arabic dictionaries install [dict-freedict-eng-ara](https://aur.archlinux.org/packages/dict-freedict-eng-ara/) (AUR), [dict-freedict-ara-eng](https://aur.archlinux.org/packages/dict-freedict-ara-eng/) (AUR).
- [Islamic tools](../Islamic_tools.md): for Hijri date conversion.
- [LibreOffice](../LibreOffice.md): set up [Bidi support](../LibreOffice.md#bidirectional-support). If you are not using a system-wide Arabic dictionary, Ayaspell extension can be installed from *Tools > Language > More Dictionaries Online > Arabic*. For language pack, install [libreoffice-still-ar](https://archlinux.org/packages/?name=libreoffice-still-ar) for the stable branch and [libreoffice-fresh-ar](https://archlinux.org/packages/?name=libreoffice-fresh-ar) for Libreoffice fresh.
- [tesseract](https://archlinux.org/packages/?name=tesseract): for OCR detection, the default data package [tesseract-data-ara](https://archlinux.org/packages/?name=tesseract-data-ara) is mostly inaccurate. Try [tesseract-data-best-ara](https://aur.archlinux.org/packages/tesseract-data-best-ara/) (AUR) see [\[1\]](https://github.com/tesseract-ocr/tesseract/issues/2047).
- [Thunderbird](../Thunderbird.md): install [thunderbird-i18n-ar](https://archlinux.org/packages/?name=thunderbird-i18n-ar) for language pack.
- [Firefox](../Firefox.md): install [firefox-i18n-ar](https://archlinux.org/packages/?name=firefox-i18n-ar) for language pack.
- [dwm](../Dwm.md): see [Dwm#Arabic Letter-shaping](../Dwm.md#arabic-letter-shaping)

### Shell and Terminal

- [st](../St.md): see [St#Arabic shaping support](../St.md#arabic-shaping-support)
- [mlterm](../Mlterm.md): see [Mlterm#Render Arabic script in Xft](../Mlterm.md#render-arabic-script-in-xft) and [Mlterm#Arabic script rendering when using fixed width fonts](../Mlterm.md#arabic-script-rendering-when-using-fixed-width-fonts)
- [bash](../Bash.md): enables by default "combining characters" ([1](https://unicode.org/L2/L2014/14109-inline-chars.pdf)) feature, which merges diacritics with previous character.
- [zsh](../Zsh.md): to properly display diacritics add `setopt COMBINING_CHARS` to your `.zshrc`.

### Vim

- See [Vim#Bidirectional support](../Vim.md#bidirectional-support) for setting up Bidi support.
- Since Vim does not map Arabic characters given by input method, motion commands do not work. A possible workaround is to set keymap within Vim without changing X11 keymap. This can be done `set keymap=arabic`, then switching between layouts via `Ctrl-^`, or by manually set langmap in `vimrc`:

```
set langmap=ضصثقفغعهخحجد;qwertyuiop[],شسيبل;asdfg,اتنمكط;hjkl\;',ئءؤرلا;zxcvb,ىةوزظ;nm،./,لآB,آN,'M,؟?,ِA,ٍS,لأG,أH,ـJ,،K,ًW,ُE,ٌR,لإT,إY,÷I,×O,؛P
```

## Fonts

Check [Font configuration/Examples#Arabic](../Font_configuration/Examples.md#arabic) for setting up font configuration. Persian fonts like [vazirmatn-fonts](https://aur.archlinux.org/packages/vazirmatn-fonts/) (AUR) also include support for Arabic letters. A list of Persian fonts can be checked from [Fonts#Persian](../Fonts.md#persian).

Multi-script (extended Arabic script) fonts:

- [noto-fonts](https://archlinux.org/packages/?name=noto-fonts) - Google Noto fonts includes *Noto Sans Arabic*, *Noto Naskh Arabic*, *Noto Sans Arabic UI*, and *Noto Kufi Arabic*. Use [noto-fonts-ar](https://aur.archlinux.org/packages/noto-fonts-ar/) (AUR) for installing these only.
- [ttf-ibm-plex](https://archlinux.org/packages/?name=ttf-ibm-plex)
- [ttf-sil-harmattan](https://aur.archlinux.org/packages/ttf-sil-harmattan/) (AUR)
- [ttf-dejavu](https://archlinux.org/packages/?name=ttf-dejavu) - Includes the monospace *DejaVu Sans Mono'* font.
- [ttf-arabeyes-fonts](https://aur.archlinux.org/packages/ttf-arabeyes-fonts/) (AUR) — Collection of free Arabic fonts that includes:
  - [KACST fonts](https://fonts.qurancomplex.gov.sa/)
  - [Thuluth script font](https://en.wikipedia.org/wiki/Thuluth)
  - Thabit: monospace font
  - Decorative: AlArabiya, AlBattar, AlHor, and others.

Sans-Serif:

- [ttf-markazi-text-variable](https://aur.archlinux.org/packages/ttf-markazi-text-variable/) (AUR)
- [ttf-rubik](https://aur.archlinux.org/packages/ttf-rubik/) (AUR)
- [ttf-tajawal](https://aur.archlinux.org/packages/ttf-tajawal/) (AUR)
- [ttf-ubuntu-arabic](https://aur.archlinux.org/packages/ttf-ubuntu-arabic/) (AUR)

Monospace:

- [ttf-cascadia-code](https://archlinux.org/packages/?name=ttf-cascadia-code) - A monospaced font by Microsoft that includes programming ligatures.
- [vazir-code-fonts](https://aur.archlinux.org/packages/vazir-code-fonts/) (AUR) - Persian font with good monospace support for Arabic.
- [otf-kawkab-mono](https://aur.archlinux.org/packages/otf-kawkab-mono/) (AUR)
- [ttf-amiri-typewriter](https://aur.archlinux.org/packages/ttf-amiri-typewriter/) (AUR) - Typewriter Naskh font based on Amiri

Bitmap:

- [Arabeyes bitmap font](https://sourceforge.net/projects/arabeyes/files/Fonts/ae_fonts/)

[Naskh](https://en.wikipedia.org/wiki/Naskh_%28script%29) (~Serif):

- [ttf-scheherazade-new](https://archlinux.org/packages/?name=ttf-scheherazade-new) — Unicode Arabic font from SIL (Alternative for Traditional Arabic font)
- [ttf-amiri](https://aur.archlinux.org/packages/ttf-amiri/) (AUR) — A classical Arabic typeface in Naskh style pioneered by Amiria Press. Its Latin characters are based on Crimson ([otf-crimson](https://archlinux.org/packages/?name=otf-crimson)) [\[2\]](https://fontsinuse.com/typefaces/82634/amiri) [\[3\]](https://github.com/skosch/Crimson)
- [ttf-qurancomplex-fonts](https://aur.archlinux.org/packages/ttf-qurancomplex-fonts/) (AUR) — Fonts by King Fahd Glorious Quran Printing Complex in al-Madinah al-Munawwarah
- [ttf-sil-lateef](https://aur.archlinux.org/packages/ttf-sil-lateef/) (AUR) — Unicode Arabic font from [SIL](https://en.wikipedia.org/wiki/SIL_International)
- [Alyamama](https://github.com/Mestaratype/AlYamama) is a new generation of Arabic typeface that blends the elegance of traditional Naskh with modern design technology. Built as a variable font with clean, optimised outlines, it is engineered for today’s high-resolution screens.

[Ruq'ah](https://en.wikipedia.org/wiki/Ruq%27ah_script), [Kufic](https://en.wikipedia.org/wiki/Kufic) (~Sans-Serif):

- [ttf-aref-ruqaa](https://aur.archlinux.org/packages/ttf-aref-ruqaa/) (AUR) - Ruq'ah typeface.
- [ttf-cairo](https://aur.archlinux.org/packages/ttf-cairo/) (AUR)
- [ttf-mada-variable](https://aur.archlinux.org/packages/ttf-mada-variable/) (AUR)
- [ttf-raqq](https://aur.archlinux.org/packages/ttf-raqq/) (AUR) - A manuscript Kufic typeface.
- [ttf-reem-kufi](https://aur.archlinux.org/packages/ttf-reem-kufi/) (AUR)
- [ttf-qahiri](https://aur.archlinux.org/packages/ttf-qahiri/) (AUR)

## Kashida justification

Kashida justification could be applied either to single letters or in-between letters. For more information, see [\[4\]](https://asibahi.github.io/thoughts/practical-arabic-justification/).

- [LibreOffice](../LibreOffice.md): [single-letter Kashida not supported](https://bugs.documentfoundation.org/show_bug.cgi?id=164522). In-between-letter Kashida is supported by applying paragraph justification.
- [LaTeX](../TeX_Live.md): [single-letter Kashida not supported](https://github.com/latex3/babel/issues/317). In-between-letter Kashida can be applied using `justification=kashida` option in Babel package. The following is a sample preamble:

```
\usepackage[
	english,
	bidi=basic,
]{babel}
\babelprovide[
	import, main,
	justification = kashida,
	transforms = kashida.plain
]{arabic}
\babelfont[arabic]{rm}{Scheherazade New}
```

- typst: [Unsupported](https://github.com/typst/typst/issues/195)

## Tips and tricks

- Disable URL encoding for links containing Arabic characters. See [Character encoding#URL encoding](../Character_encoding.md#url-encoding).

## Troubleshooting

Common issues may be solved by checking [Locale#Troubleshooting](../Locale.md#troubleshooting) and [Character encoding#Troubleshooting](../Character_encoding.md#troubleshooting) first. For problems related to letter-shaping or text direction, check [Bidi](../Bidirectional_text.md).

### XKB Lam Alif problem

[X keyboard layout](../Xorg/Keyboard_configuration.md) sends [Arabic ligature](https://en.wikipedia.org/wiki/Arabic_alphabet#Ligatures) glyphs as a single glyph. For example, Laa+Alif ligature "لا" (U+0644, U+0627) is sent as "ﻻ" (U+FEFB), and similarly for (ﻷ، ﻵ، ﻹ). This is due to a [known limitation](https://www.freedesktop.org/wiki/Software/XKeyboardConfig/XKB2Dreams) in xkb which does not allow mapping a key to more than one character. To solve this problem, run a supported input method. The input method workaround takes advantage of [Compose Sequences](https://en.wikipedia.org/wiki/Compose_key). For a technical reading on this, check [\[5\]](https://avidseeker.github.io/lam-alif/). These are confirmed to work:

- [IBus](../IBus.md): supported since [v1.5.28](https://github.com/ibus/ibus/releases/tag/1.5.28).
- [ibus-typing-booster](https://archlinux.org/packages/?name=ibus-typing-booster): supported since [2.19.0](https://github.com/mike-fabian/ibus-typing-booster/issues/379)

For a more lightweight option, you can use [Xim](../Input_method.md#xim). Add the following to your [environment variables](../Environment_variables.md):

```
XIM=none
XIM_PROGRAM=/bin/true
XIM_ARGS=
GTK_IM_MODULE=xim
QT_IM_MODULE=xim
SHORT_DESC="X compose table"
```

Alternatively, you can use [IM config wrapper script](https://salsa.debian.org/input-method-team/im-config/-/blob/devel/im-config?ref_type=heads): `im-config -n xim`.

Since QT-based programs do not have this issue, it is enough to add `export GTK_IM_MODULE=xim` to `~/.xsessionrc` or `~/.xprofile`. The issue is also fixed for [GTK4](https://gitlab.gnome.org/GNOME/gtk/-/merge_requests/6358).

> **Tip:** If input method is used, then XCompose table offers additional Arabic letters like: گ، ڤ، چ، پ, quotes «», as well as [Wikipedia:Zero-width non-joiner](https://en.wikipedia.org/wiki/Zero-width_non-joiner), by pressing the `AltGr` key. The default compose table is located in `/usr/share/X11/xkb/symbols/ara`.

### Fix Arabic legibility when using Noto Fonts

If Arabic characters are rendered in an unexpected font (e.g: Nastaliq, Urdu font, etc.), see [Font configuration/Examples#Excluding Arabic script from other languages](../Font_configuration/Examples.md#excluding-arabic-script-from-other-languages).

## See also

- [Bidirectional text](../Bidirectional_text.md)
- [Islamic tools](../Islamic_tools.md)
- [ArabEyes Project](https://arabeyes.org)
