---
title: "Input Japanese using ibus"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Input_Japanese_using_ibus"
license: "GFDL-1.3-or-later"
categories: ["Localization"]
revision: 871129
updated: "2026-04-13"
---

# Input Japanese using ibus

> **This article or section is a candidate for merging with [ibus](IBus.md).** **Notes:** Move language-independent content to [ibus](IBus.md) and Japanese-specifics to [Localization/Japanese](Localization/Japanese.md). (Discuss in [Talk:Input Japanese using ibus](https://wiki.archlinux.org/title/Talk:Input_Japanese_using_ibus))

This page explains how to get the Japanese input to work using [IBus](https://en.wikipedia.org/wiki/Intelligent_Input_Bus).

If you use SCIM, see [Smart Common Input Method platform](Smart_Common_Input_Method.md).

If you use Uim, see [Input Japanese using uim](Input_Japanese_using_uim.md).

## Installation

You need the following packages to input Japanese.

- Japanese fonts
- Japanese [input method](Input_method.md) (Kana to Kanji conversion engine)
- Input method framework: ibus

### Japanese fonts

*see also [Fonts](Fonts.md), [Font configuration](Font_configuration.md) and [Localization/Japanese](Localization/Japanese.md) for configuration or more detail.*

Recommended Japanese fonts are as follows.

#### Sans-serif

- [adobe-source-han-sans](https://github.com/adobe-fonts/source-han-sans) || [adobe-source-han-sans-jp-fonts](https://archlinux.org/packages/?name=adobe-source-han-sans-jp-fonts) or [adobe-source-han-sans-otc-fonts](https://archlinux.org/packages/?name=adobe-source-han-sans-otc-fonts)
  Open-source OTF fonts developed by Adobe.

#### Serif and Sans-serif

- [IPA fonts](https://web.archive.org/web/20200429044000/https://ipafont.ipa.go.jp/) || [otf-ipafont](https://archlinux.org/packages/?name=otf-ipafont)
  An open source OTF font set including sans-serif (Gothic) and serif (Mincho) glyphs provided by Information-technology Promotion Agency, Japan (IPA).

If you want to show [2channel Shift JIS art](https://en.wikipedia.org/wiki/2channel_Shift_JIS_art) properly, use the following fonts:

- Monapo font (AUR: [ttf-monapo](https://aur.archlinux.org/packages/ttf-monapo/) (AUR))

### ibus

[Install](Help/Reading.md#installation-of-packages) the [ibus](https://archlinux.org/packages/?name=ibus) package.

### Input method

#### Anthy

[Anthy](https://github.com/fujiwarat/ibus-anthy) is one of the most popular Japanese input methods in the open source world.

Install [ibus-anthy](https://archlinux.org/packages/?name=ibus-anthy) from the official repositories.

#### Mozc

*See [Mozc](Mozc.md).*

[Mozc](https://code.google.com/p/mozc/) is a Japanese Input Method Editor (IME) designed for multi-platform such as Chromium OS, Windows, Mac and Linux which originates from [Google Japanese Input](https://www.google.com/intl/ja/ime/).

Install [ibus-mozc](https://aur.archlinux.org/packages/ibus-mozc/) (AUR) which is available on AUR.

## Settings

### Environment variables

Apply the following [environment variables](Environment_variables.md#per-xorg-session) to Xorg:

```
GTK_IM_MODULE='ibus'
QT_IM_MODULE='ibus'
GLFW_IM_MODULE='ibus'
XMODIFIERS='@im=ibus'
```

### Using systemd

If you are [using systemd to manage your X session](Systemd/User.md#xorg-and-systemd), you will need to set the environment variables in your systemd session rather than an init script.

`~/.config/systemd/user/ibus-env.service`
```
[Unit]
Description=ibus environment initialization
Before=xorg.target

[Service]
Type=oneshot
ExecStart=/usr/bin/systemctl --user set-environment XMODIFIERS=@im=ibus
ExecStart=/usr/bin/systemctl --user set-environment GTK_IM_MODULE=ibus
ExecStart=/usr/bin/systemctl --user set-environment QT_IM_MODULE=ibus
ExecStart=/usr/bin/systemctl --user set-environment GLFW_IM_MODULE=ibus
```

`~/.config/systemd/user/ibus.service`
```
[Unit]
Description=ibus daemon
Wants=ibus-env.service
After=xorg.target

[Service]
ExecStart=/usr/bin/ibus-daemon
Restart=on-abort

[Install]
WantedBy=xorg.target
```

Lastly, you will need to [enable](Help/Reading.md#control-of-systemd-units) `ibus.service`

### ibus preferences

Configure ibus preferences by running:

```
$ ibus-setup
```

which brings forth a GUI.

Navigate to the 'Input Method' tab, click on 'Add', click on 'Japanese' and select your input method.

Now click on the newly added list entry and click on 'Preferences' to configure your input method.

#### Anthy preferences

Change 'Input Mode:' from 'Latin' to 'Hiragana'

#### After cofiguration

You can run `ibus-daemon -dr` or restart X to test your settings.

By default `Super+Space` cycles between your input methods

Provided everything went well you should be able to input Japanese in X.

## See also

- **ibus**: [GitHub repository](https://github.com/ibus/ibus)

- **Fonts**

  [Japanese fonts showcase](https://web.archive.org/web/20240105232503/http://linuxplayers.g1.xrea.com/japanese_fonts.html)

  [modified Japanese fonts](https://github.com/utuhiro78/modified-fonts)
