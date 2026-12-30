---
title: "Islamic tools"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Islamic_tools"
license: "GFDL-1.3-or-later"
categories: ["Localization"]
revision: 868344
updated: "2026-03-08"
---

# Islamic tools

**Islamic tools** are a software set for Quran, Hijri calendar, prayer times, and Qibla direction.

## Hijri

- [emacs](Emacs.md): ships with *cal-islam.el* module, which converts dates based on the algorithms specified in *Calendrical Calculations* book by Dershowitz and Reingold.
- [itools](https://aur.archlinux.org/packages/itools/) (AUR): a rewrite of *cal-islam.el* in C. Offers *ical* and *idate* analogous to *cal* and *date* utilities.
- [python-hijri-converter](https://aur.archlinux.org/packages/python-hijri-converter/) (AUR).

### Libraries

- [libitl](https://aur.archlinux.org/packages/libitl/) (AUR): Islamic Tools Library provided by [Wikipedia:Arabeyes](https://en.wikipedia.org/wiki/Arabeyes) contains a set of command-line utilities for date conversion and Islamic APIs.
- [luaHijri](https://github.com/hubaishan/luaHijri): [Lua](Lua.md) module, used by Arabic Wikipedia in the main page.
- [phphijri](https://github.com/hubaishan/phphijri)
- Supported in [java8](Java.md) and above.

## Other

### Prayer times

- [prayer-times](https://aur.archlinux.org/packages/prayer-times/) (AUR): based on the algorithm provided by [praytimes.org](https://praytimes.org/docs/calculation).
- [salahtime](https://aur.archlinux.org/packages/salahtime/) (AUR): A small C program for showing prayer time.

### Quran

- [quran-companion](https://aur.archlinux.org/packages/quran-companion/) (AUR): a modern Quran reader/player with translations.
- [zekr](https://aur.archlinux.org/packages/zekr/) (AUR): research tool for Quran.
- [quran-rofi](https://aur.archlinux.org/packages/quran-rofi/) (AUR): a [rofi](Rofi.md) script for looking up verses and chapters.
- [cnoor-git](https://aur.archlinux.org/packages/cnoor-git/) (AUR): simple framebuffer Quran viewer.

## See also

- [Umm Alqura algorithm technical reading](https://webspace.science.uu.nl/~gent0113/islam/ummalqura.htm#1394)
- [Localization/Arabic](Localization/Arabic.md)
- [Bidirectional text](Bidirectional_text.md)
