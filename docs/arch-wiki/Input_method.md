---
title: "Input method"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Input_method"
license: "GFDL-1.3-or-later"
aliases: ["Input method editor"]
categories: ["Input methods"]
revision: 888684
updated: "2026-10-25"
---

# Input method

**Related articles**

- [Fonts#Non-latin scripts](Fonts.md#non-latin-scripts)
- [Locale](Locale.md)

From [Wikipedia:Input method](https://en.wikipedia.org/wiki/Input_method):

An **input method** (or **input method editor**, commonly abbreviated as IME) is an operating system component or program that enables users to generate characters not natively available on their input devices by using sequences of characters (or mouse operations) that are natively available on their input devices. Using an input method is usually necessary for languages that have more graphemes than there are keys on the keyboard.

In simpler words, an IME is an application that allows us to use Latin characters in order to type non-Latin characters.

> **Tip:** If parts of the following text show on your screen as gibberish, please make sure you have installed a Chinese or Japanese font on your system. See [Fonts#Chinese, Japanese, Korean, Vietnamese](Fonts.md#chinese-japanese-korean-vietnamese) for a non-exhaustive list of available fonts.

Some IMEs do this through a process called [romanization](https://en.wikipedia.org/wiki/Romanization), which is the transliteration of non-Latin language sounds into the Latin equivalents that most closely resemble them. As an example, the Japanese written word for ["sake"](https://en.wikipedia.org/wiki/Sake) or "rice wine" is `酒`, also written as `さけ`, and romanized as "sake". The IME's role is to act as a middleman between the keyboard and the input fields, so that when we type "sake" it will intercept the keyboard's input, replace "sake" with `酒` or `さけ` (as chosen by users) and type the native characters for us instead of the keys we pressed.

There are also IMEs that do not make use of romanization. One of the most prominent ones, [Cangjie](https://en.wikipedia.org/wiki/Cangjie_input_method), does so by decomposing Chinese characters into their [radicals](https://en.wikipedia.org/wiki/Kangxi_radical), matching these radicals to a second set of its own internal radicals, and finally matching these internal radicals to the Latin characters. As an example, the Chinese written word for "wine" is also `酒`, which consists of the [radicals](https://en.wikipedia.org/wiki/Kangxi_radical) `氵`, `一`, `⼉`, `口` and `一`. Cangjie matches these radicals to the internal radicals `水`, `一`, `金`, `田` and `一`, and then matches these to the Latin characters `emcw`; this means that when we type "emcw", Cangjie will intercept the keyboard's input, replace "emcw" with `酒`, and type that character on the screen.

> **Tip:** For the sake of simplicity only the keyboard has been mentioned in the above examples, but an IME can actually work with a number of input sources, such as drawing characters by hand with the mouse or with a [Wacom tablet](Graphics_tablet.md).

## Input method framework

Most IMEs work as part of an **input method framework** (commonly abbreviated as IMF), which is an application that allows the user to easily switch between different IMEs. In fact, this is the exact same application that many of us unknowingly use everyday to switch between the different Latin keyboard layouts (e.g. English, Spanish, German, etc).

The most common IMF is [IBus](IBus.md) (often used in [GTK](GTK.md)-based environments like [GNOME](GNOME.md)), followed by [Fcitx5](Fcitx5.md) (mostly used in [Qt](Qt.md)-based environments like [KDE](KDE.md)), [Scim](Smart_Common_Input_Method.md), [Fcitx](Fcitx.md), and [Uim](Uim.md). Very uncommon ones include [Gcin](Gcin.md), [Nimf](Nimf.md) and Hime. [\[1\]](https://pkgstats.archlinux.de/compare/packages#packages=fcitx,fcitx5,gcin,hime,ibus,nimf,scim,uim) Additionally, [Emacs](Emacs.md) is a very popular text editor that has its own internal IMF.

See also [Wikipedia:List of input methods for Unix platforms](https://en.wikipedia.org/wiki/List_of_input_methods_for_Unix_platforms).

> **Note:** SCIM current lacks maintenance and is therefore not recommended.

## List of available input method editors

The following table shows the IMEs for various languages currently available in the Arch repositories and the [AUR](https://wiki.archlinux.org/title/Arch_User_Repository).

> **Note:** In some cases, multiple packages exist for the same IME. A good example of this is **Mozc**: as the currently most popular Japanese IME, multiple packagers have attempted over the years to create the "perfect" Mozc package. In the table below, a single Mozc package has been included for each IMF; but this does not imply that these are the only Mozc packages a user should ever consider to install.

> **Warning:** Not all the IME/IMF are up-to-date; For example, Anthy is no longer maintained and mozc is usually preferred. Some of the IMEs are also rather unpopular and not much support is provided. Check the corresponding [Localization](Localization.md) page for more information.

> **This article or section needs expansion.** **Reason:** Maybe [fcitx5-table-extra](https://archlinux.org/packages/?name=fcitx5-table-extra), [fcitx5-boshiamy](https://aur.archlinux.org/packages/fcitx5-boshiamy/) (AUR), [fcitx5-mcbopomofo-git](https://aur.archlinux.org/packages/fcitx5-mcbopomofo-git/) (AUR) can fit somewhere in there? (Discuss in [Talk:Input method](https://wiki.archlinux.org/title/Talk:Input_method))

Other following main complex scripts of China (non-Han Chinese languages), are included in Fcitx5 in Chinese languages category. They are not available in iBus: Manchu and Xibe (Tungustic languages, Mongolian script), and [Galik](https://en.wikipedia.org/wiki/Galik_alphabet) extension and Todo variant. Uygur (Turkic language, Arabic script, no method of old-Uygur script). there is no Kazakh/Kirgiz method, Uygur one should work, Kazakhstan and Mongolia use Cyrillic for Kazakh and Kyrgyzstan use cyrillic too for Kyrgyz).

| IMF<br>IME | [Fcitx5](Fcitx5.md) | [Fcitx](Fcitx.md) | [IBus](IBus.md) | [Uim](Uim.md) | [Emacs](Emacs.md) | [Scim](Smart_Common_Input_Method.md) | Hime | [Gcin](Gcin.md) | [Nimf](Nimf.md) |
|---|---|---|---|---|---|---|---|---|---|
| **Chinese** |  |  |  |  |  |  |  |  |  |
| [Rime](Rime.md) | [fcitx5-rime](https://archlinux.org/packages/?name=fcitx5-rime) | [fcitx-rime](https://aur.archlinux.org/packages/fcitx-rime/) (AUR) | [ibus-rime](https://archlinux.org/packages/?name=ibus-rime) | – | – | – | – | – | built-in |
| [Pinyin](https://en.wikipedia.org/wiki/Pinyin)<br>[Libpinyin](https://github.com/libpinyin/libpinyin) | [fcitx5-chinese-addons](https://archlinux.org/packages/?name=fcitx5-chinese-addons) | built-in | [ibus-libpinyin](https://archlinux.org/packages/?name=ibus-libpinyin) (replaces the older [ibus-pinyin](https://aur.archlinux.org/packages/ibus-pinyin/) (AUR)) | – | – | [scim-pinyin](https://aur.archlinux.org/packages/scim-pinyin/) (AUR) | – | – | built-in |
| [Zhuyin](https://github.com/chewing/libchewing) | [fcitx5-chewing](https://archlinux.org/packages/?name=fcitx5-chewing) | [fcitx-chewing](https://aur.archlinux.org/packages/fcitx-chewing/) (AUR) | [ibus-chewing](https://archlinux.org/packages/?name=ibus-chewing) | – | – | [scim-chewing](https://aur.archlinux.org/packages/scim-chewing/) (AUR) | – | – | built-in |
| [Cangjie](https://en.wikipedia.org/wiki/Cangjie_input_method)<br>[Sucheng](https://en.wikipedia.org/wiki/Simplified_Cangjie)<br>[SmartCangjie](https://en.wikipedia.org/wiki/zh:%E5%BF%AB%E9%80%9F%E5%80%89%E9%A0%A1%E8%BC%B8%E5%85%A5%E6%B3%95) | [fcitx5-table-extra](https://archlinux.org/packages/?name=fcitx5-table-extra) | [fcitx-table-extra](https://aur.archlinux.org/packages/fcitx-table-extra/) (AUR) | [ibus-table-chinese](https://archlinux.org/packages/?name=ibus-table-chinese) | – | – | [scim-tables](https://aur.archlinux.org/packages/scim-tables/) (AUR) | – | – | – |
| [Wubi](https://en.wikipedia.org/wiki/Wubi_method) | built-in | built-in | [ibus-table](https://archlinux.org/packages/?name=ibus-table) | built-in | – | [scim-tables](https://aur.archlinux.org/packages/scim-tables/) (AUR) | – | – | – |
| [SunPinyin](https://github.com/sunpinyin/sunpinyin) | – | [fcitx-sunpinyin](https://aur.archlinux.org/packages/fcitx-sunpinyin/) (AUR) | [ibus-sunpinyin](https://archlinux.org/packages/?name=ibus-sunpinyin) | – | – | – | – | – | – |
| **Japanese** |  |  |  |  |  |  |  |  |  |
| [Mozc](Mozc.md) | [fcitx5-mozc](https://archlinux.org/packages/?name=fcitx5-mozc), [fcitx5-mozc-ut](https://aur.archlinux.org/packages/fcitx5-mozc-ut/) (AUR) | [fcitx-mozc-ut](https://aur.archlinux.org/packages/fcitx-mozc-ut/) (AUR) | [ibus-mozc](https://aur.archlinux.org/packages/ibus-mozc/) (AUR) | – | [emacs-mozc](https://aur.archlinux.org/packages/emacs-mozc/) (AUR) | – | – | – | – |
| [Anthy](https://github.com/ibus/ibus-anthy) | [fcitx5-anthy](https://archlinux.org/packages/?name=fcitx5-anthy) | [fcitx-anthy](https://aur.archlinux.org/packages/fcitx-anthy/) (AUR) | [ibus-anthy](https://archlinux.org/packages/?name=ibus-anthy) | *built-in* | – | – | *built-in* | *built-in* | *built-in* |
| [SKK](https://github.com/ueno/libskk) | [fcitx5-skk](https://archlinux.org/packages/?name=fcitx5-skk) | [fcitx-skk](https://aur.archlinux.org/packages/fcitx-skk/) (AUR) | [ibus-skk](https://archlinux.org/packages/?name=ibus-skk) | *built-in* | – | – | – | – | – |
| [KKC](https://github.com/ueno/libkkc) | [fcitx5-kkc](https://archlinux.org/packages/?name=fcitx5-kkc) | [fcitx-kkc](https://aur.archlinux.org/packages/fcitx-kkc/) (AUR) | [ibus-kkc](https://archlinux.org/packages/?name=ibus-kkc) | – | – | – | – | – | – |
| [CSKK](https://github.com/naokiri/cskk) | [fcitx5-cskk](https://aur.archlinux.org/packages/fcitx5-cskk/) (AUR) | – | – | – | – | – | – | – | – |
| **Korean** |  |  |  |  |  |  |  |  |  |
| [Libhangul](https://github.com/libhangul/libhangul) | [fcitx5-hangul](https://archlinux.org/packages/?name=fcitx5-hangul) | [fcitx-hangul](https://aur.archlinux.org/packages/fcitx-hangul/) (AUR) | [ibus-hangul](https://archlinux.org/packages/?name=ibus-hangul) | *built-in* | – | [scim-hangul](https://aur.archlinux.org/packages/scim-hangul/) (AUR) | – | – | *built-in* |
| **Vietnamese** |  |  |  |  |  |  |  |  |  |
| [UniKey](https://www.unikey.org/en/) | [fcitx5-unikey](https://archlinux.org/packages/?name=fcitx5-unikey) | [fcitx-unikey](https://aur.archlinux.org/packages/fcitx-unikey/) (AUR) | [ibus-unikey](https://archlinux.org/packages/?name=ibus-unikey) | – | – | – | – | – | – |
| [m17n](https://www.nongnu.org/m17n/) | [fcitx5-m17n](https://archlinux.org/packages/?name=fcitx5-m17n) | [fcitx-m17n](https://aur.archlinux.org/packages/fcitx-m17n/) (AUR) | [ibus-m17n](https://aur.archlinux.org/packages/ibus-m17n/) (AUR) | – | – | [scim-m17n](https://aur.archlinux.org/packages/scim-m17n/) (AUR) | – | – | – |
| [Bamboo](https://github.com/BambooEngine/bamboo-core) | [fcitx5-bamboo](https://archlinux.org/packages/?name=fcitx5-bamboo) | – | [ibus-bamboo](https://aur.archlinux.org/packages/ibus-bamboo/) (AUR), [ibus-lotus](https://aur.archlinux.org/packages/ibus-lotus/) (AUR) | – | – | – | – | – | – |
| [Lotus](https://github.com/LotusInputMethod/fcitx5-lotus) | [fcitx5-lotus](https://aur.archlinux.org/packages/fcitx5-lotus/) (AUR) | – | – | – | – | – | – | – | – |
| **Indic** |  |  |  |  |  |  |  |  |  |
| [Avro](https://linux.omicronlab.com/) (Bangla) | – | – | [ibus-avro-git](https://aur.archlinux.org/packages/ibus-avro-git/) (AUR) | – | – | – | – | – | – |
| [Helakuru](https://helakuru.lk/) (Sinhala) | – | – | [ibus-helakuru](https://aur.archlinux.org/packages/ibus-helakuru/) (AUR) | – | – | – | – | – | – |
| [m17n](https://www.nongnu.org/m17n/) | [fcitx5-m17n](https://archlinux.org/packages/?name=fcitx5-m17n) | [fcitx-m17n](https://aur.archlinux.org/packages/fcitx-m17n/) (AUR) | [ibus-m17n](https://aur.archlinux.org/packages/ibus-m17n/) (AUR) | – | – | [scim-m17n](https://aur.archlinux.org/packages/scim-m17n/) (AUR) | – | – | – |
| [OpenBangla Keyboard](https://openbangla.github.io/) (Bangla) | [fcitx5-openbangla-git](https://aur.archlinux.org/packages/fcitx5-openbangla-git/) (AUR) | – | [openbangla-keyboard](https://aur.archlinux.org/packages/openbangla-keyboard/) (AUR) | – | – | – | – | – | – |
| Sayura (Sinhala) | [fcitx5-sayura](https://archlinux.org/packages/?name=fcitx5-sayura) | [fcitx-sayura](https://aur.archlinux.org/packages/fcitx-sayura/) (AUR) | – | – | – | – | – | – | – |
| [Varnam](https://www.varnamproject.com/) | – | – | [govarnam-ibus-git](https://aur.archlinux.org/packages/govarnam-ibus-git/) (AUR) | – | – | – | – | – | – |
| **Mongol bichig (Mongolian Script, not Cyrillic)** |  |  |  |  |  |  |  |  |  |
| [Mongolian\|Script](https://en.wikipedia.org/wiki/Mongolian_script) | in prefs, Chinese => Mongolian （bichig) | – | [ibus-table-others](https://aur.archlinux.org/packages/ibus-table-others/) (AUR) | – | – | – | – | – | – |
| **Tibetan** |  |  |  |  |  |  |  |  |  |
| 3 main methods ewts, tcrc, wylie | in prefs, Chinese => Tibetan, or [fcitx5-m17n](https://archlinux.org/packages/?name=fcitx5-m17n)+[m17n-db](https://archlinux.org/packages/?name=m17n-db) | – | [ibus-m17n](https://aur.archlinux.org/packages/ibus-m17n/) (AUR)+[m17n-db](https://archlinux.org/packages/?name=m17n-db) | – | – | – | – | – | – |
| **Multilingual** |  |  |  |  |  |  |  |  |  |
| Autocomplete and spellcheck | – | – | [ibus-typing-booster](https://archlinux.org/packages/?name=ibus-typing-booster) | – | – | – | – | – |  |

## Configuration

In order for your [desktop environment](Desktop_environment.md) to properly register an installed input method framework as available and assign it to handle user input, a set of [environment variables](Environment_variables.md) must be configured accordingly.

> **Note:** If these variables are not set, both [GTK](GTK.md) and [Qt](Qt.md) will attempt to read the system's [locale](Locale.md) settings to determine which IMF they should use, but this process relies on guesswork and can be very error-prone. For a properly working system, you should always opt to explicitly set these variables yourself.

> **Tip:** If for some reason you wish to completely disable your [desktop environment](Desktop_environment.md) from handling input via an IMF (**NOT** recommended in [GNOME](GNOME.md) due to tight integration with [IBus](IBus.md)), then you may either leave these variables unset or, in the case of [GTK](GTK.md) and [Qt](Qt.md), you can replace their values with: `GTK_IM_MODULE=gtk-im-context-simple` and `QT_IM_MODULE=simple`.

### Fcitx5

See [Fcitx5#Integration](Fcitx5.md#integration) for more information.

### Fcitx

See [Fcitx](Fcitx.md) for more information.

```
GTK_IM_MODULE=fcitx
QT_IM_MODULE=fcitx
XMODIFIERS=@im=fcitx
```

### IBus

See [IBus](IBus.md) for more information.

```
GTK_IM_MODULE=ibus
QT_IM_MODULE=ibus
XMODIFIERS=@im=ibus
```

### Uim

See [Uim](Uim.md) for more information.

```
GTK_IM_MODULE=uim
QT_IM_MODULE=uim
XMODIFIERS=@im=uim
```

### Emacs

> **The factual accuracy of this article or section is disputed.** **Reason:** This needs to be verified. (Discuss in [Talk:Input method](https://wiki.archlinux.org/title/Talk:Input_method))

According to [this Fcitx wiki entry](https://fcitx-im.org/wiki/Input_method_related_environment_variables#LC_CTYPE), *"in some case, including emacs and java. Emacs has a historical bug, that under en_US.UTF-8 or similar locale, it will never use XIM (Though emacs is a gtk app, it use XIM). The only way to walkaround this is to use LC_CTYPE to fix this."*

### Scim

See [Scim](Smart_Common_Input_Method.md) for more information.

```
GTK_IM_MODULE=scim
QT_IM_MODULE=scim
XMODIFIERS=@im=scim
```

### Xim

```
GTK_IM_MODULE=xim
QT_IM_MODULE=xim
```

## See also

- [Fedora:I18N/InputMethods](https://fedoraproject.org/wiki/I18N/InputMethods)
- [Gentoo:Input methods](https://wiki.gentoo.org/wiki/Input_methods)
- [Wikipedia:Input method](https://en.wikipedia.org/wiki/Input_method)
