---
title: "Localization/Chinese"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Localization/Chinese"
license: "GFDL-1.3-or-later"
categories: ["Localization"]
revision: 860962
updated: "2026-01-12"
---

# Localization/Chinese

**Related articles**

- [Localization/Simplified Chinese](Simplified_Chinese.md)
- [Localization\_(正體中文)/Chinese\_(正體中文)](https://wiki.archlinux.org/title/Localization_%28%E6%AD%A3%E9%AB%94%E4%B8%AD%E6%96%87%29/Chinese_%28%E6%AD%A3%E9%AB%94%E4%B8%AD%E6%96%87%29)

This article describes how to set up a Chinese language environment.

## Fonts

- adobe source han fonts 思源字体
  - [adobe-source-han-sans-cn-fonts](https://archlinux.org/packages/?name=adobe-source-han-sans-cn-fonts) - Simplified Chinese OpenType/CFF Sans fonts
  - [adobe-source-han-sans-tw-fonts](https://archlinux.org/packages/?name=adobe-source-han-sans-tw-fonts) - Traditional Chinese OpenType/CFF Sans fonts
  - [adobe-source-han-sans-hk-fonts](https://archlinux.org/packages/?name=adobe-source-han-sans-hk-fonts) - Hong Kong Chinese OpenType/CFF Sans fonts
  - [adobe-source-han-serif-cn-fonts](https://archlinux.org/packages/?name=adobe-source-han-serif-cn-fonts) - Simplified Chinese OpenType/CFF Serif fonts
  - [adobe-source-han-serif-tw-fonts](https://archlinux.org/packages/?name=adobe-source-han-serif-tw-fonts) - Traditional Chinese OpenType/CFF Serif fonts
  - [adobe-source-han-serif-hk-fonts](https://archlinux.org/packages/?name=adobe-source-han-serif-hk-fonts) - Hong Kong Chinese OpenType/CFF Serif fonts
- noto Chinese fonts (include adobe source han fonts and other fonts)
  - [noto-fonts](https://archlinux.org/packages/?name=noto-fonts) - Google Noto TTF fonts
  - [noto-fonts-cjk](https://archlinux.org/packages/?name=noto-fonts-cjk) - Google Noto CJK fonts
  - [noto-fonts-emoji](https://archlinux.org/packages/?name=noto-fonts-emoji) - Google Noto emoji fonts
  - [noto-fonts-sc](https://aur.archlinux.org/packages/noto-fonts-sc/) (AUR) - Noto CJK-SC fonts for Simplified Chinese
  - [noto-fonts-tc](https://aur.archlinux.org/packages/noto-fonts-tc/) (AUR) - Noto CJK-TC fonts for Traditional Chinese
- wqy fonts
  - [wqy-microhei](https://archlinux.org/packages/?name=wqy-microhei) - WenQuanYi Micro Hei font family (also known as Hei, Gothic or Dotum) is a sans-serif style derived from Droid Sans Fallback, it offers high quality CJK outline font and it is extremely compact (~5M).
  - [wqy-zenhei](https://archlinux.org/packages/?name=wqy-zenhei) - Hei Ti Style (sans-serif) Chinese Outline font embedded with bitmapped Song Ti (also supporting Japanese (partial) and Korean characters).
  - [wqy-bitmapfont](https://archlinux.org/packages/?name=wqy-bitmapfont) - Bitmapped Song Ti (serif) Chinese font.
- arphic fonts
  - [ttf-arphic-ukai](https://archlinux.org/packages/?name=ttf-arphic-ukai) - *Kaiti* (brush stroke) Unicode font (enabling anti-aliasing is suggested)
  - [ttf-arphic-uming](https://archlinux.org/packages/?name=ttf-arphic-uming) - *Mingti* (printed) Unicode font
- [opendesktop-fonts](https://archlinux.org/packages/?name=opendesktop-fonts) - *New Sung* font, previously is ttf-fireflysung package
- [ttf-hannom](https://archlinux.org/packages/?name=ttf-hannom) - Chinese and Vietnamese ttf fonts
- Standard fonts of Traditional Chinese
  - [ttf-tw](https://aur.archlinux.org/packages/ttf-tw/) (AUR) - Kai and Song traditional Chinese font from the Ministry of Education of Taiwan
  - [ttf-twcns-fonts](https://aur.archlinux.org/packages/ttf-twcns-fonts/) (AUR) Chinese TrueType fonts by Ministry of Education of Taiwan government, supporting CNS11643 standard, including Kai and Sung fontface.
- Windows Chinese fonts
  - [ttf-ms-win8-zh_cn](https://aur.archlinux.org/packages/ttf-ms-win8-zh_cn/) (AUR) - windows8 simple Chinese fonts.
  - [ttf-ms-win8-zh_tw](https://aur.archlinux.org/packages/ttf-ms-win8-zh_tw/) (AUR) - windows8 traditional Chinese fonts.
  - [ttf-ms-win10-zh_cn](https://aur.archlinux.org/packages/ttf-ms-win10-zh_cn/) (AUR) - windows10 simple Chinese fonts.
  - [ttf-ms-win10-zh_tw](https://aur.archlinux.org/packages/ttf-ms-win10-zh_tw/) (AUR) - windows10 traditional Chinese fonts.
  - [ttf-ms-win11-zh_cn](https://aur.archlinux.org/packages/ttf-ms-win11-zh_cn/) (AUR) - windows11 simple Chinese fonts.
  - [ttf-ms-win11-zh_tw](https://aur.archlinux.org/packages/ttf-ms-win11-zh_tw/) (AUR) - windows11 traditional Chinese fonts.
- [ttf-i.bming](https://aur.archlinux.org/packages/ttf-i.bming/) (AUR) - CJK serif font that emphasis on an old-style typeface.
- [ttf-sarasa-gothic](https://archlinux.org/packages/?name=ttf-sarasa-gothic) - Sarasa Gothic, which is a CJK monospaced font based on Iosevka and Source Han Sans.

- [Founder Type](https://github.com/kistoryg/FounderTypeFonts) fonts 方正字体

- [MiSans](https://hyperos.mi.com/font/en/) fonts 小米字体
  - [otf-misans](https://aur.archlinux.org/packages/otf-misans/) (AUR)
  - [otf-misans-tc](https://aur.archlinux.org/packages/otf-misans-tc/) (AUR) - MiSans TC covers Traditional Chinese
  - [otf-misans-l3](https://aur.archlinux.org/packages/otf-misans-l3/) (AUR) - [MiSans L3](https://hyperos.mi.com/font/en/rare-word/) specifically covers Level-3 rare words (and does not include Level-1 and -2 characters)

- LINE Seed fonts
  - [otf-line-seed-tw](https://aur.archlinux.org/packages/otf-line-seed-tw/) (AUR) - LINE Seed TW font (OTF)
  - [ttf-line-seed-tw](https://aur.archlinux.org/packages/ttf-line-seed-tw/) (AUR) - LINE Seed TW font (TTF)

## Input methods

See [Input method#List of available input method editors](../Input_method.md#list-of-available-input-method-editors)
