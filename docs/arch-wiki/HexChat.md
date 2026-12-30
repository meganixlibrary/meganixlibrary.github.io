---
title: "HexChat"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/HexChat"
license: "GFDL-1.3-or-later"
categories: ["Internet Relay Chat"]
revision: 859554
updated: "2025-12-31"
---

# HexChat

> **Note:** Upstream's git repository has been [archived since February 2024](https://github.com/hexchat/hexchat), it is no longer maintained.

[HexChat](https://hexchat.github.io/) is a multi-platform IRC client for [GTK](GTK.md).

## Installation

[Install](https://wiki.archlinux.org/title/Arch_User_Repository#Installing_and_upgrading_packages) [hexchat](https://aur.archlinux.org/packages/hexchat/) (AUR). The development version is [hexchat-git](https://aur.archlinux.org/packages/hexchat-git/) (AUR).

For spell checking install [enchant](https://archlinux.org/packages/?name=enchant), see [Language checking](Language_checking.md) for available dictionaries. Restart HexChat for changes to take an effect.

## Configuration

HexChat stores configuration files in `~/.config/hexchat`, XChat does so in `~/.xchat2`.

### SSL and SASL

Enable SSL and SASL in Network List (`Ctrl+S`) > Network name > Edit. See also [Configuring SASL for Hexchat](https://libera.chat/guides/hexchat).

### GNOME integration

To use the new Notifications and messaging tray, activate the following options in Settings > Preferences > Chatting > Alerts:

- Show tray balloons
- Blink tray icon (optional)
- Enable system tray icon: unchecked (the icon appears automatically if you have pending notifications)

## Troubleshooting

### Missing tray icon

See [bug report](https://github.com/hexchat/hexchat/issues/14)

If HexChat was loaded *before* the panel containing its icon, for example when the panel is forcibly reloaded, the icon may be invisible. [\[1\]](https://bugs.launchpad.net/ubuntu/+source/xchat/+bug/410525) To restore the icon, run:

```
$ hexchat --existing --command="set gui_tray 0"
$ hexchat --existing --command="gui apply"
$ hexchat --existing --command="set gui_tray 1"
$ hexchat --existing --command="gui apply"
```

Or restore the main window with:

```
$ hexchat --existing --command="gui show"
```

## See also

- [HexChat documentation](https://hexchat.readthedocs.io/)
- [HexChat Themes](https://hexchat.github.io/themes.html)
