---
title: "Localization/Indic"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Localization/Indic"
license: "GFDL-1.3-or-later"
categories: ["Localization"]
revision: 885961
updated: "2026-09-20"
---

# Localization/Indic

**Related articles**

- [Internationalization](../Localization.md)

This page explains how setup your Arch installation in order to input [Indic languages](https://en.wikipedia.org/wiki/Indo-Aryan_languages).

## All Indic

### Fonts

The following packages provide fonts for a variety of Indic scripts:

- [ttf-freebanglafont](https://aur.archlinux.org/packages/ttf-freebanglafont/) (AUR) - Font for Bangla
- [ttf-indic-otf](https://archlinux.org/packages/?name=ttf-indic-otf) - Indic OpenType Fonts collection (containing ttf-freebanglafont), provides the character [U+0CA0](https://www.fileformat.info/info/unicode/char/ca0/index.htm) "ಠ"
- [lohit-fonts](https://aur.archlinux.org/packages/lohit-fonts/) (AUR) - Indic TrueType fonts from Fedora Project (containing Oriya Fonts and more)
- [ttf-devanagarifonts](https://aur.archlinux.org/packages/ttf-devanagarifonts/) (AUR) - Devanagari TrueType fonts (contains 283 fonts)
- [ttf-gurmukhi-fonts_sikhnet](https://aur.archlinux.org/packages/ttf-gurmukhi-fonts_sikhnet/) (AUR) - TrueType Gurmukhi fonts (gurbaniwebthick,prabhki)
- [ttf-gurmukhi_punjabi](https://aur.archlinux.org/packages/ttf-gurmukhi_punjabi/) (AUR) - TTF Gurmukhi / Punjabi (contains 252 fonts)
- [ttf-gujrati-fonts](https://aur.archlinux.org/packages/ttf-gujrati-fonts/) (AUR) - TTF Gujarati fonts (Avantika,Gopika,Shree768)
- [ttf-kannada-font](https://aur.archlinux.org/packages/ttf-kannada-font/) (AUR) - Kannada, the language of Karnataka state in India
- [ttf-lklug](https://aur.archlinux.org/packages/ttf-lklug/) (AUR) - Sinhala Unicode font
- [ttf-tamil](https://aur.archlinux.org/packages/ttf-tamil/) (AUR) - Tamil Unicode fonts
- [ttf-urdufonts](https://aur.archlinux.org/packages/ttf-urdufonts/) (AUR) - Urdu fonts (Jameel Noori Nastaleeq (+kasheeda), Nafees Web Naskh, PDMS Saleem Quran Font) and font configuration to set Jameel Noori Nastaleeq as default font for Urdu
- [ttf-malayalam-fonts-meta](https://aur.archlinux.org/packages/ttf-malayalam-fonts-meta/) (AUR) - Meta package providing all Malayalam Unicode Fonts released by [Swathanthra Malayalam Computing](https://smc.org.in) packaged from upstream releases.
- <https://fonts.atipra.in/samaano.html> isn't packaged, but provides a monospace variant relevant for terminal emulators. There're more fonts on that domain.

> **Note:** Some applications like [Firefox](../Firefox.md) and [desktop environments](../Desktop_environment.md) will use *ttf-font* ([ttf-dejavu](https://archlinux.org/packages/?name=ttf-dejavu), [ttf-liberation](https://archlinux.org/packages/?name=ttf-liberation), [ttf-bitstream-vera](https://archlinux.org/packages/?name=ttf-bitstream-vera), [ttf-droid](https://archlinux.org/packages/?name=ttf-droid), [gnu-free-fonts](https://archlinux.org/packages/?name=gnu-free-fonts), [noto-fonts](https://archlinux.org/packages/?name=noto-fonts), [ttf-croscore](https://archlinux.org/packages/?name=ttf-croscore), [ttf-ibm-plex](https://archlinux.org/packages/?name=ttf-ibm-plex), etc.) by default. The *gnu-free-font* package does not have full support for Indic characters alignment. Thus, consider using **noto-fonts** over *ttf-dejavu* or *gnu-free-fonts* as a *ttf-font* source.

### Locale

Setting up the [locale](../Locale.md) with the instructions from the dedicated page will ensure that applications use appropriate localization when available.

### Input methods

See [Input method#List of available input method editors](../Input_method.md#list-of-available-input-method-editors).

## Sinhalese

This section describes how to get [Sinhalese](https://en.wikipedia.org/wiki/Sinhalese_language) Unicode support and Sinhalese Unicode input to work using [IBus](../IBus.md) (sayura-ibus) or [scim](../Smart_Common_Input_Method.md) (sayura-scim).

### Fonts

For Sinhala support, you can install any of these [fonts](../Fonts.md):

- [noto-fonts](https://archlinux.org/packages/?name=noto-fonts) - Noto Sans Sinhala, a sans serif font.
- [gnu-free-fonts](https://archlinux.org/packages/?name=gnu-free-fonts) - FreeSerif, a serif font.
- [ttf-lklug](https://aur.archlinux.org/packages/ttf-lklug/) (AUR) - LKLUG, a serif font.

#### Guide to install Sinhala Unicode Font

Download <https://sinhala.sourceforge.net/files/lklug.ttf> \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2025-08-15—HTTP 404\] and place it in `/usr/share/fonts`.

Then Run the following command

```
fc-cache -fv
```

And proceed to the below steps..

### Locale

Edit /etc/locale.gen. Uncomment following line

```
si_LK UTF-8
```

Run following program

```
locale-gen
```

Immediately you will be able to read Sinhala Unicode in your programs (If not You may need to restart the relavent programs. eg: Firefox)

### Input methods

See [Input method#List of available input method editors](../Input_method.md#list-of-available-input-method-editors).

## See also

- [sinhala linux](https://sinhala.sourceforge.net/) - sinhala linux's Official Homepage
- [sayura-scim](https://www.sayura.net/im/) - sayura-scim's Official Homepage
- [LKLUG](https://web.archive.org/web/20121109082936/http://www.lug.lk/) - Lanka Linux User Group (Sinhala Linux Mailing List)
- [Sinhala Unicode Group (සිංහල යුනිකෝඩ් සමූහය)](https://groups.google.com/group/Sinhala-Unicode)
- [Enabling Unicode Sinhala in GNU/Linux HOWTO](https://www.nongnu.org/sinhala/doc/howto/sinhala-howto.html)
