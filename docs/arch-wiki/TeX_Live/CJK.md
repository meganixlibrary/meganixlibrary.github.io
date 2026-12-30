---
title: "TeX Live/CJK"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/TeX_Live/CJK"
license: "GFDL-1.3-or-later"
categories: ["TeX"]
revision: 860215
updated: "2026-01-05"
---

# TeX Live/CJK

A guide for typesetting *C*hinese, *J*apanese, and *K*orean documents with TeX Live.

## Installation

Language-specific fonts and macro packages are made available by [installing](../Help/Reading.md#installation-of-packages) the appropriate package(s) from the [texlive-lang](https://archlinux.org/groups/x86_64/texlive-lang/) group:

- [texlive-langchinese](https://archlinux.org/packages/?name=texlive-langchinese)
- [texlive-langjapanese](https://archlinux.org/packages/?name=texlive-langjapanese)
- [texlive-langkorean](https://archlinux.org/packages/?name=texlive-langkorean)

Other fonts can be installed through methods outlined in [Fonts#Installation](../Fonts.md#installation). You may also be interested in [making Tex Live fonts available to Fontconfig](../TeX_Live.md#making-fonts-available-to-fontconfig) (but this is not strictly necessary).

Users of [poppler](https://archlinux.org/packages/?name=poppler)-based PDF viewers like [Evince](../GNOME/Document_viewer.md) should [install poppler-data as an additional dependency](../PDF,_PS_and_DjVu.md#engines) to properly display PDF documents containing CJK characters. (This appears unnecessary if CJK fonts from [noto-fonts-cjk](https://archlinux.org/packages/?name=noto-fonts-cjk) are used.)

Needless to say, your [locale](../Locale.md) should have a character encoding that can deal with [special characters](CJK.md#see-also) (such as UTF-8) and you should also have an [input method editor](../Input_method.md) installed. The (Simplified/Traditional) Chinese, Japanese, and Korean subpages of [Localization](../Localization.md) also contain information pertaining to locales and fonts.

## Typesetting

> **This article or section needs expansion.** **Reason:** The [texlive-langkorean](https://archlinux.org/packages/?name=texlive-langkorean) package provides some of the packages from the ko.TeX bundle, "a comprehensive Korean typesetting system together with packages kotex-oblivoir, kotex-plain, kotex-utils, cjk-ko, xetexko, and luaxexko" [\[1\]](http://mirrors.ctan.org/language/korean/kotex-utf/README). ko.TeX is not mentioned in the Korean Overleaf article, so a section for it here could be nice. It is, however, briefly mentioned by the [Wikibooks:LaTeX/Internationalization#Korean](https://en.wikibooks.org/wiki/LaTeX/Internationalization#Korean) link from [#See also](CJK.md#see-also). (Discuss in [Talk:TeX Live/CJK](https://wiki.archlinux.org/title/Talk:TeX_Live/CJK))

[Overleaf](https://en.wikipedia.org/wiki/Overleaf)'s online documentation has articles covering different methods for CJK typesetting that are also applicable to TeX Live installations on Arch Linux:

- <https://overleaf.com/learn/latex/Chinese>
- <https://overleaf.com/learn/latex/Japanese>
- <https://overleaf.com/learn/latex/Korean>

> **Warning:** The `CJK` and `CJKutf8` macro packages (of which [the former provides the latter](https://git.savannah.gnu.org/gitweb/?p=cjk.git;a=blob;f=texinput/CJKutf8.sty;hb=HEAD#l1)) are [in maintenance mode and obsolete](https://www.nongnu.org/cjk/). If possible, use "recent TeX engines like luatex, XeTeX or upTeX (which are all part of TeXLive)" instead.

### Fonts

A table of some font families/files mentioned in the Overleaf articles, and their respective packages can be found below:

| Language | Font family/file | Package |
|---|---|---|
| **Chinese** | BabelStone Han | [ttf-babelstone-han](https://aur.archlinux.org/packages/ttf-babelstone-han/) (AUR) |
| **Japanese** | IPAMincho | [otf-ipafont](https://archlinux.org/packages/?name=otf-ipafont) |
| **Japanese** | IPAGothic | [otf-ipafont](https://archlinux.org/packages/?name=otf-ipafont) |
| **Japanese** | TakaoMincho | [otf-takao](https://aur.archlinux.org/packages/otf-takao/) (AUR) |
| **Japanese** | TakaoGothic | [otf-takao](https://aur.archlinux.org/packages/otf-takao/) (AUR) |
| **Korean** | `UnGungseo.ttf` | [texlive-langkorean](https://archlinux.org/packages/?name=texlive-langkorean) |
| **Korean** | `gulim.ttf` | [texlive-langkorean](https://archlinux.org/packages/?name=texlive-langkorean) |

You can set fonts with `\setCJKtypefont{font}` when using [ctex](https://ctan.org/pkg/ctex) or [xeCJK](https://ctan.org/pkg/xecjk). (`\settypejfont{font}` can be used with [the pTeX engine](CJK.md#ptex-engine).) `type` can take on the values of `main`, `sans`, and `mono`. `font` is the *font family* for user/system fonts and the *font file* for TeX Live fonts.

### pTeX engine

Overleaf's [Japanese#The pTeX engine](https://www.overleaf.com/learn/latex/Japanese#The_pTeX_engine) provides a `latexmkrc` file that is meant to be used with the [latemk](https://ctan.org/pkg/latexmk) utility from [texlive-doc](https://archlinux.org/packages/?name=texlive-doc). Running `latexmk` on Arch Linux without any arguments will only produce a DVI file from the example document. Use the `-pdfdvi` option to also produce a PDF file from the DVI file. See [latexmk(1)](https://man.archlinux.org/man/latexmk.1) or `latexmk -help` for more information.

As briefly mentioned in the Overleaf article, [upLaTeX](https://ctan.org/pkg/uplatex) (similarly to [pLaTeX](https://ctan.org/pkg/platex)) "provides pLaTeX2ε macros for [upTeX](https://ctan.org/pkg/upTeX)", a "Unicode version of [pTeX](https://ctan.org/pkg/ptex)".

## Troubleshooting

### CTeX-kit

Solutions to common problems when using a [CTeX-kit](https://github.com/CTeX-org/ctex-kit) collection/package like `ctex` or `xeCJK`.

#### ctexhook.sty not found

The following error may be encountered when compiling a Japanese or Korean document:

```
! LaTeX Error: File `ctexhook.sty' not found.
```

[Install](../Help/Reading.md#installation-of-packages) the [texlive-langchinese](https://archlinux.org/packages/?name=texlive-langchinese) package to obtain `ctexhook.sty`. This is required even for non-Chinese typeset documents.

#### Missing or inconsistent fonts

Japanese or Korean PDF documents may have missing characters or inconsistent font weights. When no CJK font is specified, the default font Fandol will be used. However, Fandol is "[designed for Chinese typesetting](https://www.ctan.org/pkg/fandol)" and thus unsuitable for Japanese and Korean. Explicitly [set a Japanese or Korean font](CJK.md#fonts) to avoid this issue.

### LuaLaTeX

Solutions to common problems when using LuaLaTeX to compile documents.

#### luatexja.sty not found

The following error may be encountered when compiling a Chinese or Korean document with a `ctex` document class:

```
! LaTeX Error: File `luatexja.sty' not found.
```

[Install](../Help/Reading.md#installation-of-packages) the [texlive-langjapanese](https://archlinux.org/packages/?name=texlive-langjapanese) package to obtain `luatexja.sty`. This is required even for non-Japanese typeset documents.

#### Resource problems with large fonts

When using large fonts like those from [noto-fonts-cjk](https://archlinux.org/packages/?name=noto-fonts-cjk), document compilation can be [resource intensive and time consuming](https://tex.stackexchange.com/questions/479744/what-is-the-least-resource-intensive-way-to-generate-the-luatex-font-cache-for-a) due to font cache generation. Subsequent compilations should be much quicker though. One possible workaround (besides using a smaller font) is to [trim the font by removing glyph names](https://tex.stackexchange.com/a/479753). Bear in mind that doing this may have [consequences](https://tex.stackexchange.com/questions/479744/what-is-the-least-resource-intensive-way-to-generate-the-luatex-font-cache-for-a/479753#comment1212228_479753).

## See also

- [Wikibooks:LaTeX/Special Characters](https://en.wikibooks.org/wiki/LaTeX/Special_Characters)
- [Wikibooks:LaTeX/Internationalization#Chinese](https://en.wikibooks.org/wiki/LaTeX/Internationalization#Chinese)
- [Wikibooks:LaTeX/Internationalization#Japanese](https://en.wikibooks.org/wiki/LaTeX/Internationalization#Japanese)
- [Wikibooks:LaTeX/Internationalization#Korean](https://en.wikibooks.org/wiki/LaTeX/Internationalization#Korean)
