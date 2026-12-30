---
title: "PrBoom"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PrBoom"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 798816
updated: "2024-01-29"
---

# PrBoom

[PrBoom](https://prboom.sourceforge.net/) is a cross-platform version of the classic 3D first person shooter [Doom](https://en.wikipedia.org/wiki/Doom_%28video_game%29) from id Software. Originally written for Microsoft Windows, PrBoom has since been ported to Linux and many other platforms. It offers a number of enhancements over the original game, including OpenGL rendering and high video resolutions, while attempting to remain true to the original Doom in terms of play. You will need the original Doom data, unless you install the FreeDoom package (see below).

## Installation

Install the [prboom](https://aur.archlinux.org/packages/prboom/) (AUR) package.

## Usage

To use prboom, the original data files are required. An [IWAD](https://zdoom.org/wiki/IWAD) - short for Internal WAD - is the main resource file for a Doom-engine game, containing all the game's original sounds, levels, and graphics. With an IWad file with default settings (unless you already have `~/.prboom/prboom.cfg` edited):

```
# prboom -iwad /path/to/file
```

To change window resolution (you must disable fullscreen in options in-game):

```
# prboom -width 800 -height 600 -iwad /path/to/file
```

A full list of settings can be found in [prboom(6)](https://www.mankier.com/6/prboom).

## Server

To start a server:

```
# prboom-game-server
```

By default it listens on port `5030`, so to join the game:

```
# prboom -net localhost:5030 -iwad /path/to/file
```

## Music

If music is not working, then follow these steps. Install [timidity++](https://archlinux.org/packages/?name=timidity%2B%2B) and [freepats-general-midi](https://archlinux.org/packages/?name=freepats-general-midi), then add:

`/etc/timidity++/timidity.cfg`
```
dir /usr/share/timidity/freepats
source /etc/timidity++/freepats/freepats.cfg
```

Please note that freepats is an incomplete soundfont; therefore it will not play every instrument used by Doom and Doom 2. You should consider installing an alternative [SoundFont](MIDI.md#list-of-soundfonts).

## See also

[Wikipedia:PrBoom](https://en.wikipedia.org/wiki/PrBoom)
