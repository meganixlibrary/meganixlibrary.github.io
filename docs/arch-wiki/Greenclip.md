---
title: "Greenclip"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Greenclip"
license: "GFDL-1.3-or-later"
categories: ["X server"]
revision: 828609
updated: "2025-03-10"
---

# Greenclip

**Related articles**

- [Rofi](Rofi.md)

[Greenclip](https://github.com/erebe/greenclip) is a simple [clipboard manager](Clipboard.md#managers) designed to be integrated with [rofi](Rofi.md) and written in [Haskell](Haskell.md).

## Installation

[Install](Help/Reading.md#installation-of-packages) the [rofi-greenclip](https://aur.archlinux.org/packages/rofi-greenclip/) (AUR) package.

## Usage

Spawn the daemon with `/usr/bin/greenclip daemon` or [start/enable](Help/Reading.md#control-of-systemd-units) `greenclip.service`.

Show entries as a list within [rofi](Rofi.md) using: `rofi -modi "clipboard:greenclip print" -show clipboard -run-command '{cmd}'`.

The entry that you have selected will be in your [clipboard](Clipboard.md) now.

Configuration file is placed in `~/.config/greenclip.toml`.

To clear all clipboard history, run `greenclip clear`.

## Troubleshooting

### Unable to record clipboard on i3wm

Put the following in the i3 configuration file. No need to start the service. [greenclip issue #70](https://web.archive.org/web/20200910190637/https://github.com/erebe/greenclip/issues/70)

`~/.config/i3/config`
```
# clipboard tool
exec --no-startup-id greenclip daemon>/dev/null
bindsym $mod+c exec --no-startup-id rofi -modi "clipboard:greenclip print" -show clipboard
```
