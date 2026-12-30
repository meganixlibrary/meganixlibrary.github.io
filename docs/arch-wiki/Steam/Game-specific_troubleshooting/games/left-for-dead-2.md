---
title: "Steam/Game-specific troubleshooting: Games: Left for Dead 2"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Left_for_Dead_2"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Left for Dead 2

## Missing Chinese font

L4D2 looks for the [WenQuanYi](https://en.wikipedia.org/wiki/WenQuanYi) font to render Chinese text with. You can either install a package that provides the font, such as [wqy-zenhei](https://archlinux.org/packages/?name=wqy-zenhei) or [ttf-ms-fonts](https://aur.archlinux.org/packages/ttf-ms-fonts/) (AUR), or configure a [fallback font](../../../Font_configuration.md#match-tests):

`/etc/fonts/local.conf (or ~/.config/fontconfig/fonts.conf)`
```
...
         <match target="pattern">
                <test qual="any" name="family">
                        <string>WenQuanYi Zen Hei</string>
                </test>
                <edit name="family" mode="assign" binding="same">
                        <string>Source Han Sans CN</string>
                </edit>
        </match>
...
```

## Game Light Too Dark

Reasons of too dim in-game environment light varies, one of which is dedicated GPU is not employed.

According to multiple steam [guide](https://steamcommunity.com/sharedfiles/filedetails/?id=2816736620), please run this game using NVIDIA GPU **with 32-bit libraries support**.
