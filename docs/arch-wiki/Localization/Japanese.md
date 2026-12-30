---
title: "Localization/Japanese"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Localization/Japanese"
license: "GFDL-1.3-or-later"
categories: ["Localization"]
revision: 870741
updated: "2026-04-08"
---

# Localization/Japanese

**Related articles**

- [Internationalization](../Localization.md)
- [Input method](../Input_method.md)
- [Input Japanese using uim](../Input_Japanese_using_uim.md)
- [Mozc](../Mozc.md)
- [Fcitx](../Fcitx.md)
- [Fcitx5](../Fcitx5.md)

This article describes how to set up a Japanese language environment and input method. It only covers the general and recommended cases . For full details on alternatives (e.g. Japanese input on [tty](../Getty.md) or less common input method frameworks), see their respective It does not cover setting up Japanese input on the console/[tty](../Getty.md).

## Fonts

To display Japanese characters, a Japanese (or Chinese) font must be installed. If text appears as gibberish on your screen, ensure you have an appropriate Japanese (Chinese can also suffice) font installed on your system.

Some recommended Japanese fonts are as follows (see [Fonts](../Fonts.md) or [Font configuration](../Font_configuration.md) for more fonts or their configuration):

- [adobe-source-han-sans-jp-fonts](https://archlinux.org/packages/?name=adobe-source-han-sans-jp-fonts) - Japanese OpenType/CFF fonts, style Gothic (sans-serif).
- [adobe-source-han-serif-jp-fonts](https://archlinux.org/packages/?name=adobe-source-han-serif-jp-fonts) - Japanese OpenType/CFF fonts, style Mincho (serif).
- [noto-fonts-cjk](https://archlinux.org/packages/?name=noto-fonts-cjk) - Google Noto CJK fonts.
- [otf-ipafont](https://archlinux.org/packages/?name=otf-ipafont) - Formal style Japanese Gothic (sans-serif) and Mincho (serif) fonts set; one of the highest quality open source font. Default of openSUSE-ja.
- [otf-ipaexfont](https://archlinux.org/packages/?name=otf-ipaexfont) - An updated version of ipafont.
- [ttf-jigmo](https://archlinux.org/packages/?name=ttf-jigmo) - Japanese Kanji font set. The official successor to [ttf-hanazono](https://aur.archlinux.org/packages/ttf-hanazono/) (AUR) (serif).
- [ttf-sazanami](https://archlinux.org/packages/?name=ttf-sazanami) - Japanese free TrueType font. This is outdated and not maintained any more, but may be defined as a fallback font on several environments.
- [ttf-koruri](https://aur.archlinux.org/packages/ttf-koruri/) (AUR) - Japanese TrueType font obtained by mixing MPLUS and Open Sans
- [ttf-monapo](https://aur.archlinux.org/packages/ttf-monapo/) (AUR) - Japanese fonts to show [2channel Shift JIS art](https://en.wikipedia.org/wiki/2channel_Shift_JIS_art) properly.
- [ttf-mplus-git](https://aur.archlinux.org/packages/ttf-mplus-git/) (AUR) - Modern Gothic style Japanese outline fonts. It includes all of Japanese Hiragana/Katakana, Basic Latin, Latin-1 Supplement, Latin Extended-A, IPA Extensions and most of Japanese Kanji, Greek, Cyrillic, Vietnamese with 7 weights (proportional) or 5 weights (monospace).
- [ttf-vlgothic](https://archlinux.org/packages/?name=ttf-vlgothic) - Japanese Gothic fonts. Default of Debian/Fedora/Vine Linux
- [ttf-kanjistrokeorders](https://aur.archlinux.org/packages/ttf-kanjistrokeorders/) (AUR) - KanjiStrokeOrders font that indicates the stroke order of characters.

## Locale

*See [locale](../Locale.md) for details.*

Locales are used to correctly display regional or language/locale-specific standards. To ensure the Japanese locale is enabled, confirm that `ja_JP.utf8` is in the output of:

```
$ locale -a
```

To enable the Japanese locale, uncomment `ja_JP.utf8` in `/etc/locale.gen`:

`/etc/locale.gen`
```
...
#ja_JP.EUC-JP EUC-JP
ja_JP.UTF-8 UTF-8
#ka_GE.UTF-8 UTF-8
...
```

Afterwards, regenerate your locale:

```
# locale-gen
```

> **Note:** UTF-8 character sets are generally recommended over others.

## Japanese Input

To type Japanese characters using a Western keyboard, an [input method](../Input_method.md) (or **input method editor (IME)**) is required to convert [**rōmaji**](https://en.wikipedia.org/wiki/Romaji) into [kana](https://en.wikipedia.org/wiki/Kana) or [kanji](https://en.wikipedia.org/wiki/Kanji).[Wikipedia:Romanization of Japanese](https://en.wikipedia.org/wiki/Romanization_of_Japanese) To conveniently switch between different IMEs (e.g. to switch between English and Japanese input), IMEs often function as part of an [Input Method Framework (IMF)](../Input_method.md#input-method-framework) to enable easily switching between different keyboard layouts.

### Input Method Framework (IMF)

The most common IMFs are [IBus](../IBus.md) (more common for [GTK](../GTK.md)-based environments) and [Fcitx5](../Fcitx5.md) (more common for [Qt](../Qt.md)-based environments), which support all available Japanese IMEs. For a full overview of IMFs and supported IMEs, see [this table](../Input_method.md#list-of-available-input-method-editors). This article only briefly covers installation and configuration of [#Fcitx5](Japanese.md#fcitx5) and [#IBus](Japanese.md#ibus).

#### Fcitx5

> **Note:**
> - The [Fcitx](../Fcitx.md) package has been superseded by [Fcitx5](../Fcitx5.md) since November 2020, and Fcitx has been put in maintenance mode. Users are recommended to use Fcitx5 instead of Fcitx.
> - [fcitx5](https://archlinux.org/packages/?name=fcitx5) only contains the basic framework, while the [fcitx5-im](https://archlinux.org/groups/x86_64/fcitx5-im/) group also includes [input method modules](../Fcitx5.md#input-method-modules) for [GTK](../GTK.md) and [Qt](../Qt.md) applications, and a [configuration tool](../Fcitx5.md#configuration-tool). This covers most cases.

In most cases, [installing](../Help/Reading.md#installation-of-packages) the [fcitx5-im](https://archlinux.org/groups/x86_64/fcitx5-im/) group suffices. For full details and instructions, see [Fcitx5#Installation](../Fcitx5.md#installation).

> **Tip:**
> - The [fcitx5-im](https://archlinux.org/groups/x86_64/fcitx5-im/) group supports most [GTK](../GTK.md) and [Qt](../Qt.md) applications. If you are noticing issues, you can install [fcitx5-qt4-git](https://aur.archlinux.org/packages/fcitx5-qt4-git/) (AUR), [fcitx5-qt6-git](https://aur.archlinux.org/packages/fcitx5-qt6-git/) (AUR), and/or [fcitx5-lua](https://archlinux.org/packages/?name=fcitx5-lua) for [Qt4](../Qt.md), [Qt6](../Qt.md), and date and time support respectively.
> - Fcitx ships with a limited number of themes, which can be configured using the config tool. For more details on themes and appearance, see [Fcitx5#Themes](../Fcitx5.md#themes) for more themes and information.

To enable Fcitx5, configure at least the following environment variables:

```
GTK_IM_MODULE=fcitx
QT_IM_MODULE=fcitx
XMODIFIERS=@im=fcitx
```

> **Note:** Do **not** replace `fcitx` with `fcitx5` even if using Fcitx5.

Best *per user* option might be to `export` them in your personal ~/.bash_profile.

#### IBus

[Install](../Help/Reading.md#installation-of-packages) the [ibus](https://archlinux.org/packages/?name=ibus) package. See [IBus#Installation](../IBus.md#installation) for more information.

### Input Method Editor (IME)

Both [Fcitx5](../Fcitx5.md) and [IBus](../IBus.md) support all available Japanese IMEs. Follow the instructions for installing the IME of your choosing. If in doubt, [#Mozc](Japanese.md#mozc) is a good recommendation.

#### Mozc

From the project's [home page](https://github.com/google/mozc):

**Mozc** is a Japanese [input method](../Input_method.md) editor (IME) designed for multi-platform such as Android OS, Apple OS X, Chromium OS, GNU/Linux and Microsoft Windows. This OpenSource project originates from [Google Japanese Input](https://www.google.com/intl/ja/ime/).

[Install](../Help/Reading.md#installation-of-packages) the [Mozc](../Mozc.md) version for the IMF of your choosing (e.g. [fcitx5-mozc](https://archlinux.org/packages/?name=fcitx5-mozc) for Fcitx5 or [ibus-mozc](https://aur.archlinux.org/packages/ibus-mozc/) (AUR) for IBus support).

> **Tip:** Mozc can also be enabled in [Emacs](../Emacs.md) by installing the [emacs-mozc](https://aur.archlinux.org/packages/emacs-mozc/) (AUR) package.

#### Anthy

> **Note:** Anthy has been effectively dead since 2009.[\[1\]](https://osdn.net/projects/anthy/)

Anthy is supported or built into most IMFs, though it is effectively dead.

[Install](../Help/Reading.md#installation-of-packages) the Anthy version for the IMF of your choosing (e.g. [fcitx5-anthy](https://archlinux.org/packages/?name=fcitx5-anthy) for Fcitx5 or [ibus-anthy](https://archlinux.org/packages/?name=ibus-anthy) for IBus support).

To be able to switch between the input methods add "Anthy" as such within the configuration menu. Shortcuts and behavior are able to be altered within the configuration menu of the addons.

Standard shortcut to switch between ひらがな(Hiragana), カタカナ(Katakana) and Romaji (roman alphabet) is `Ctrl+,`. While typing the word written appears underlined. Hit `Space` two times to list alternative writings and Kanjis.

### SKK (libskk)

[Simple Kana to Kanji (SKK)](https://github.com/ueno/libskk) is a basic kana to kanji conversion method based on [Emacs](../Emacs.md). It was designed by Dr. Masahiko Sato (Professor Emeritus, Kyoto University) (old link) and created in 1987.[\[2\]](https://flex.phys.tohoku.ac.jp/texi/faq-mule/faq-mule_13.html) A unique feature of SKK is that it converts words one by one (single-word conversion), without analysing syntax or grammar.

[Install](../Help/Reading.md#installation-of-packages) the libskk version for the IMF of your choosing (e.g. [fcitx5-skk](https://archlinux.org/packages/?name=fcitx5-skk) for Fcitx5 or [ibus-skk](https://archlinux.org/packages/?name=ibus-skk) for IBus support).

> **Tip:** Installing [fcitx5-skk](https://archlinux.org/packages/?name=fcitx5-skk) or [ibus-skk](https://archlinux.org/packages/?name=ibus-skk) installs the [skk-jisyo](https://archlinux.org/packages/?name=skk-jisyo) dictionary package. The SKK dictionary can be managed with the optional [skktools](https://archlinux.org/packages/?name=skktools) package.

### KKC (libkkc)

From the project's [GitHub page](https://github.com/ueno/libkkc):

**libkkc** provides a converter from Kana-string to Kana-Kanji-mixed-string. It was named after kkc.el in GNU Emacs, a simple Kana Kanji converter, while libkkc tries to convert sentences in a bit more complex way using N-gram language models.

[Install](../Help/Reading.md#installation-of-packages) the libkkc version for the IMF of your choosing (e.g. [fcitx5-kkc](https://archlinux.org/packages/?name=fcitx5-kkc) for Fcitx5 or [ibus-kkc](https://archlinux.org/packages/?name=ibus-kkc) for IBus support).

### Google CGI API for Japanese Input

*Available IM frameworks: uim*

[Google CGI API for Japanese Input](https://www.google.co.jp/ime/cgiapi.html) (Google-CGIAPI-Jp) is CGI service to provide Japanese conversion on the Internet by Google. It can be used on [web browser](https://www.google.com/transliterate). Its conversion engine seems to be equivalent to Google Japanese Input, so conversion quality is probably better than Mozc.

> **Note:** This service sends/receives preedits and candidates as plain text (as of 2012-09).

You can use it via [uim](../Uim.md). Choose "Google-CGIAPI-Jp" on uim-im-switcher-gtk/gtk3/qt4 or uim-pref-gtk/gtk3/qt4.

## See also

- [Gentoo:How to read and write in Japanese](https://wiki.gentoo.org/wiki/How_to_read_and_write_in_Japanese)
