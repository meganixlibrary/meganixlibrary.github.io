---
title: "Ripcord"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Ripcord"
license: "GFDL-1.3-or-later"
categories: ["Instant messaging"]
revision: 852783
updated: "2025-11-15"
---

# Ripcord

[Ripcord](https://cancel.fm/ripcord/) is a lightweight desktop chat client for group-centric services like [Slack](Slack.md) and [Discord](Discord.md) built upon the [Qt](Qt.md) toolkit. It is proprietary, closed-source software released under a [shareware license](https://cancel.fm/ripcord/shareware-redistribution/) which allows the Discord module to be used free of charge while locking Slack usage behind purchase.

## Installation

Install the [ripcord](https://aur.archlinux.org/packages/ripcord/) (AUR) package.

## Emoji glitch

There is a bug with some emoji fonts (known: [noto-fonts-emoji](https://archlinux.org/packages/?name=noto-fonts-emoji), [ttf-joypixels](https://aur.archlinux.org/packages/ttf-joypixels/) (AUR), [ttf-twemoji](https://aur.archlinux.org/packages/ttf-twemoji/) (AUR)) which generates rendering glitches, currently not fixed.

Emoji fonts known to behave well include [ttf-twemoji-color](https://aur.archlinux.org/packages/ttf-twemoji-color/) (AUR) and [ttf-symbola](https://aur.archlinux.org/packages/ttf-symbola/) (AUR), so it is recommended to use one of them. Otherwise, the Experimental tab of the Preferences window offers an option to override the system font for Ripcord only.

Some users have reported that [using system libraries](Ripcord.md#using-system-libraries) solves the issue.

For further updates and information, see the relevant [ticket](https://dev.cancel.fm/tktview?name=d2dc78360c) on the issue tracker.

## Using system libraries

> **Warning:** The following hack is not supported or guaranteed to work in any way.

The Ripcord AppImage bundles its own copy of required libraries, which are also used by the AUR package. It is however possible to force the program to load libraries preexisting in the system. The main advantage of this is better integration with the [desktop environment](Desktop_environment.md) and Arch as a whole. The main disadvantage is that system libraries might be incompatible with the Ripcord release in use.

> **Note:** [ripcord-arch-libs](https://aur.archlinux.org/packages/ripcord-arch-libs/) (AUR) replaces [ripcord](https://aur.archlinux.org/packages/ripcord/) (AUR) and automates the following procedure.

Otherwise, you may proceed as follows:

- Install packages [qt5-base](https://archlinux.org/packages/?name=qt5-base), [qt5-imageformats](https://archlinux.org/packages/?name=qt5-imageformats), [qt5-multimedia](https://archlinux.org/packages/?name=qt5-multimedia), [qt5-svg](https://archlinux.org/packages/?name=qt5-svg), [qt5-websockets](https://aur.archlinux.org/packages/qt5-websockets/) (AUR) and [qt5-x11extras](https://archlinux.org/packages/?name=qt5-x11extras) (more may be necessary, if you find so please amend this list).
- Reach directory `/usr/lib/ripcord` or, if you would rather not touch managed files, download the AppImage, run it with `--appimage-extract` and cd to `squashfs-root`.
- Wipe or better move to a backup location the contents of the `lib` folder you find there, leaving the folder itself intact.
- Run `ln -s /usr/lib/libsodium.so lib/libsodium.so.18`.
- Delete or move to a backup location the whole `plugins` folder.
- Set environment variable `QT_QPA_PLATFORM_PLUGIN_PATH=/usr/lib/qt/plugins`.

Finally, run the executable.

## IME

If you need to use an [input method](Input_method.md) framework, [IBus](IBus.md) is known to behave well out of the box, while [Fcitx](Fcitx.md) seems to require following the steps in [using system libraries](Ripcord.md#using-system-libraries).
