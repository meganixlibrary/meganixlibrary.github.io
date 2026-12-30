---
title: "Telegram"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Telegram"
license: "GFDL-1.3-or-later"
categories: ["Instant messaging"]
revision: 878318
updated: "2026-06-07"
---

# Telegram

[Telegram](https://en.wikipedia.org/wiki/Telegram_%28software%29) is a cloud-based cross-platform instant messaging service with optional end-to-end encryption. Account creation requires a phone number.

> **Note:** Although the telegram client(s) are open source, the server side is proprietary and centralised, therefore having privacy issues. Use at your own risk as data is controlled by a centralised company.

## Installation

You can use one of following methods in order to use Telegram:

### Graphical clients

- **Telegram Desktop** — The official application built by Arch Linux.
  <https://desktop.telegram.org> || [telegram-desktop](https://archlinux.org/packages/?name=telegram-desktop)

- **64Gram** — Unofficial feature-rich Telegram Desktop fork.
  <https://64gr.am> || [64gram-desktop](https://aur.archlinux.org/packages/64gram-desktop/) (AUR)

- **Ayugram** — Desktop Telegram client with good customization and Ghost mode.
  <https://github.com/AyuGram/AyuGramDesktop> || [ayugram-desktop](https://aur.archlinux.org/packages/ayugram-desktop/) (AUR)

- **Kotatogram** — Unofficial experimental Telegram Desktop fork.
  <https://kotatogram.github.io/> || [kotatogram-desktop](https://aur.archlinux.org/packages/kotatogram-desktop/) (AUR)

- **Materialgram** — Telegram Desktop fork with material icons and some improvements.
  <https://github.com/kukuruzka165/materialgram> || [materialgram-bin](https://aur.archlinux.org/packages/materialgram-bin/) (AUR)

- **Paper Plane** — Chat over Telegram on a modern and elegant client.
  <https://github.com/paper-plane-developers/paper-plane> || [paper-plane](https://aur.archlinux.org/packages/paper-plane/) (AUR)

- **Yukigram** — Unofficial patch-based Telegram Desktop fork,with features from 64Gram and Kotatogram.
  <https://github.com/yukigram/yukigram> || [yukigram-desktop](https://aur.archlinux.org/packages/yukigram-desktop/) (AUR)

### Web-based clients

Two official browser-agnostic clients exist: [Telegram WebK](https://web.telegram.org/k/) and [Telegram WebA](https://web.telegram.org/a/), while the [Telegram Chrome app](https://telegram.org/dl/webogram/chromeapp) for [Chromium](Chromium.md)-based browser is also available. There are also third-party clients:

- **Franz** — An [open-source](https://github.com/meetfranz/franz) web-based application that can be used for various instant messaging software.
  <https://meetfranz.com/> || [franz](https://aur.archlinux.org/packages/franz/) (AUR)

- **Hamsket** — A GPL-licensed alternative to Franz, forked from the last open sources of Rambox.
  <https://github.com/TheGoddessInari/hamsket> || [hamsket](https://aur.archlinux.org/packages/hamsket/) (AUR)

### Chat client plugins

Some multi-purpose chat clients provide a plugin for Telegram:

- **[Pidgin](Pidgin.md)** — [libpurple](https://aur.archlinux.org/packages/libpurple/) (AUR) Telegram plugin implemented using official tdlib client library. Needs TD_API_ID and TD_API_HASH env vars to be set for makepkg.
  <https://github.com/ars3niy/tdlib-purple> || [telegram-tdlib-purple-git](https://aur.archlinux.org/packages/telegram-tdlib-purple-git/) (AUR)

### Command-line clients

- **Telegram messenger CLI** — A command-line interface for Telegram which uses the readline interface.
  <https://github.com/kenorb-contrib/tg> || [telegram-cli-git](https://aur.archlinux.org/packages/telegram-cli-git/) (AUR)

- **tg** — Telegram terminal client.
  <https://github.com/paul-nameless/tg> || [telegram-tg](https://aur.archlinux.org/packages/telegram-tg/) (AUR)

- **nchat** — A terminal-based chat client with support for Telegram.
  <https://github.com/d99kris/nchat> || [nchat-git](https://aur.archlinux.org/packages/nchat-git/) (AUR)

- **telega.el** — GNU Emacs Telegram client.
  <https://github.com/zevlg/telega.el> || Available through [MELPA](https://melpa.org/#/telega)

- **telegram-send** — A command-line tool to directly send messages or files via Telegram.
  <https://github.com/rahiel/telegram-send> || [python-telegram-send](https://aur.archlinux.org/packages/python-telegram-send/) (AUR)

## Tips and tricks

### File chooser style

See [Qt#Configuration of Qt 5/6 applications under environments other than KDE Plasma](Qt.md#configuration-of-qt-56-applications-under-environments-other-than-kde-plasma)

### Wayland support

See [GNOME/Troubleshooting#Cursor size or theme issues on Wayland](GNOME/Troubleshooting.md#cursor-size-or-theme-issues-on-wayland).

See [Wayland#Qt](Wayland.md#qt) for generic instructions.

### xdg-open scheme handler

If you want to use [xdg-open](Xdg-utils.md#xdg-open) for `t.me` links and receive an error not finding a handler for `tg`, run:

```
$ xdg-mime default org.telegram.desktop.desktop application/x-xdg-protocol-tg
$ xdg-mime default org.telegram.desktop.desktop x-scheme-handler/tg
```

### Real-time priority

> **This article or section is out of date.** **Reason:** Latest [openal](https://archlinux.org/packages/?name=openal) supports [rtkit](https://archlinux.org/packages/?name=rtkit) that allows to set priority for unprivileged processes (Discuss in [Talk:Telegram](https://wiki.archlinux.org/title/Talk:Telegram))

If you get the following error:

`$ Telegram`
```
[ALSOFT] (EE) Failed to set real-time priority for thread: Operation not permitted (1)
```

Install [realtime-privileges](https://archlinux.org/packages/?name=realtime-privileges), [add](Users_and_groups.md#group-management) yourself to the `realtime` group and reboot. See [Realtime process management#Configuring PAM](Realtime_process_management.md#configuring-pam) for details.

### HiDPI scaling

> **The factual accuracy of this article or section is disputed.** **Reason:** This may lead to problems when opening files from Telegram (e.g. opening pdf with Okular will inherit the variable). (Discuss in [Talk:Telegram](https://wiki.archlinux.org/title/Talk:Telegram))

> **This article or section is out of date.** **Reason:** These instructions are likely not relevant to the modern Qt (Discuss in [Talk:Telegram](https://wiki.archlinux.org/title/Talk:Telegram))

If you have Qt scaling enabled on your system, and the scaling factor is not an integer, you may encounter problems like [pixelated images and icons](https://github.com/telegramdesktop/tdesktop/issues/23953). you may need to disable [high-DPI scaling](HiDPI.md#qt-5) for Telegram separately.

Unset `QT_SCREEN_SCALE_FACTORS` [environment variable](Desktop_entries.md#modify-environment-variables) as follows:

`$HOME/.local/share/applications/org.telegram.desktop.desktop`
```
...
Exec=env -u QT_SCREEN_SCALE_FACTORS telegram-desktop -- %u
...
DBusActivatable=false
...
```

You may need to perform [Desktop entries#Update database of desktop entries](Desktop_entries.md#update-database-of-desktop-entries) afterwards.

Also consider disabling *Default interface scale* in Settings and enabling *Enable precise High DPI scaling* in Settings -> *Advanced* -> *Experimental settings* to avoid incorrect scaling when launch by `xdg-open` (e.g. opening `tg://` link).

### Audio backend

As Telegram makes use of [OpenAL](https://github.com/kcat/openal-soft), it is possible to configure the audio settings by editing its [config files](https://github.com/kcat/openal-soft/blob/master/alsoftrc.sample), i.e. `~/.config/alsoft.conf`, or the [environment variables](Environment_variables.md) listed [here](https://github.com/kcat/openal-soft/blob/master/docs/env-vars.txt).

In case sound is not working due to an invalid audio backend being used, it can be overwritten by setting the [environment variable](Environment_variables.md) `ALSOFT_DRIVERS` or the `drivers` property in the `[general]` section of the OpenAL config. The drivers value `"pulse,"` for example would try pulseaudio first and then fallback to the default driver list.

### Fcitx support for Qt 6 Telegram

Telegram-desktop is built against Qt 6 since 3.4.2-2. Users upgrading from an older version might notice [Fcitx](Fcitx.md) stop working for this application. To make it work again, install [fcitx-qt6](https://aur.archlinux.org/packages/fcitx-qt6/) (AUR). If using [Fcitx5](Fcitx5.md), install [fcitx5-im](https://archlinux.org/groups/x86_64/fcitx5-im/).

### Changing the default file browser

Telegram Desktop uses the [File Manager DBus Interface](https://www.freedesktop.org/wiki/Specifications/file-manager-interface/) to open the file browser. The spec does not allow to choose the preferred one, ensure you have only one file browser installed.

Do not confuse file browsers with file dialogs which are parts of toolkits and is covered by [#File chooser style](Telegram.md#file-chooser-style).

## See also

- [Arch Linux](https://t.me/archlinuxgroup) - Unofficial group for discussing everything about Arch Linux.
- [ArchWikiBot](https://t.me/archwikibot) - Inline bot for searching through ArchWiki pages.
- [Planet Arch Linux & News](https://t.me/planetarch) - Channel with recent Planet Arch updates and Latest News in one place.
- [Arch Linux: Recent package updates](https://t.me/archlinux_updates) - Channel with recent package updates in Arch Linux repositories.
