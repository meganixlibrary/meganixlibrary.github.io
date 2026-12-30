---
title: "ePSXe"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/EPSXe"
license: "GFDL-1.3-or-later"
categories: ["Gaming", "Emulation"]
revision: 857958
updated: "2025-12-20"
---

# ePSXe

[ePSXe](https://en.wikipedia.org/wiki/ePSXe) (enhanced PSX emulator) is a PlayStation emulator for x86-based PC hardware with Microsoft Windows or Linux, as well as devices running Android. It was written by three authors, using the aliases *Calb*, *\_Demo\_* and *Galtor*. ePSXe is closed source with the exception of the application programming interface (API) for its plug-ins.

## Installation

> **Warning:** The installation and use of this emulator requires a Sony PlayStation BIOS file. In most jurisdictions, you may not use such a file to play games in a PSX emulator if you do not own a Sony PlayStation, Sony PSOne or Sony PlayStation 2 console as it is a violation of copyright law.

[Install](Help/Reading.md#installation-of-packages) [epsxe](https://aur.archlinux.org/packages/epsxe/) (AUR), along with any [plugins](https://aur.archlinux.org/packages?K=epsxe-plugin). Also, you should have a legally obtained BIOS file handy and place them in `~/.epsxe/bios`.

Add yourself to the `games` [user group](Users_and_groups.md#group-management). If the group does not exist, [create it](Users_and_groups.md#group-management) first.

## Configuration

Configure video and sound by going to *Config > Video* and *Config > Sound* respectively, and configuring the plugins you want. Verify that they are working by clicking the Test buttons in each of the windows.

The CD-ROM path should be set by default. You can check it by going to *Config > Cdrom*.

Set up the controls for player one by going to *Config > Game Pad > Port 1 > Pad 1*.

## Playing

Run a game from your CD-ROM by clicking *File > Run CDROM*.

Load up a game from an ISO by clicking *File > Run ISO*.

You can manipulate game states by going to *Run > Save State (F1)* and *Run > Load State (F3)*, or using the hotkeys `F1` and `F3`.

## Troubleshooting

### Sound device not found

If the sound plugin does not work and you are using [ALSA](Advanced_Linux_Sound_Architecture.md), see [Advanced Linux Sound Architecture#OSS emulation](Advanced_Linux_Sound_Architecture.md#oss-emulation).

## See also

- ePSXe - <https://www.epsxe.com/>
- Pete's PSX plugins - <http://www.pbernert.com/index.htm>
