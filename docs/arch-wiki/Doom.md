---
title: "Doom"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Doom"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 885769
updated: "2026-09-16"
---

# Doom

**Related articles**

- [List of games](List_of_games.md)
- [Gaming](Gaming.md)
- [Brutal Doom](Brutal_Doom.md)

From [Wikipedia](https://en.wikipedia.org/wiki/Doom_%281993_video_game%29):

Doom is a first-person shooter game developed and published by id Software. Released on December 10, 1993, for DOS.

Following Doom's success, the source code for the Doom engine was released under GNU GPLv2 in 1997 by John Carmack (the original source code can be found at <https://github.com/id-Software/DOOM>). It now lives on in multiple ports, though you will still need to have a copy of the original game's data to play it and Doom 2 (also called the "IWAD").

## Installation

### Games/WADs

Also see [List of games#Shooters (FPS, third person)](List_of_games/shooters-fps-third-person.md) for more Doom-related packages. You can find WADs created by the community in the [IDGames archive](https://www.doomworld.com/idgames/) and other sites.

#### Freedoom

[Freedoom](https://freedoom.github.io/) aims to be a completely free and open source reimagining of Doom. Its WADs are intended to function as drop-in replacements for the commercial files compatible with the entire back catalog of Doom mods, thus enabling users to access them without the need to purchase non-free software. Install [freedoom](https://aur.archlinux.org/packages/freedoom/) (AUR).

#### Doom Shareware

The [doom1-wad](https://aur.archlinux.org/packages/doom1-wad/) (AUR) package supplies the original Doom shareware IWAD.

### Engines

A *source port* is a game engine that can be used to play Doom. Most Doom source ports support common [command-line options](https://doomwiki.org/wiki/Parameter). Below is a table that describes the most commonly used ones.

| Command-line option | Description |
|---|---|
| -iwad doom2.wad | Use *doom2.wad* as the IWAD (Internal WAD) data-file. |
| -file scythe.wad | Load *scythe.wad* as the PWAD (Patch WAD). Use this option to load maps and mods created by the community. |
| -skill 4 | Set the difficulty setting to *Ultra-violence*. |
| -playdemo demo1.lmp | Load user demo. Note that you need to have matching versions of WAD(s). You also need to set the correct game engine compatibility level setting. |

The most widely used source ports include the following.

#### GZDoom

An updated version of ZDoom, [GZDoom](https://zdoom.org) is the go-to standard for compatibility with the most mods and games based on the Doom engine. Install the [gzdoom](https://aur.archlinux.org/packages/gzdoom/) (AUR) package to install it.

#### UZDoom

[UZDoom](https://zdoom.org) is a GZDoom fork with similar goals as GZDoom. Install [uzdoom](https://aur.archlinux.org/packages/uzdoom/) (AUR).

#### Chocolate Doom

[Chocolate Doom](https://www.chocolate-doom.org) is a port that tries to be as historically-accurate to the original games as possible. Install [chocolate-doom](https://aur.archlinux.org/packages/chocolate-doom/) (AUR).

#### DOOM Retro

[DOOM Retro](http://doomretro.com/) is based off of Chocolate Doom, but tailored to the project author's taste. Install [doomretro](https://archlinux.org/packages/?name=doomretro).

#### DSDA-Doom

[DSDA-Doom](https://github.com/kraflab/dsda-doom) is a modern successor of PrBoom family of source ports. It is named after the [Doom Speed Demo Archive](https://dsdarchive.com) and it includes features facilitating Doom speedrunning, among other improvements. Install [dsda-doom](https://aur.archlinux.org/packages/dsda-doom/) (AUR).

#### Zandronum

Zandronum is a source port in the ZDoom family. Like its predecessor Skulltag, its main area of focus is on delivering great multiplayer support. It's packaged on the AUR as [zandronum](https://aur.archlinux.org/packages/zandronum/) (AUR) package.

You can also install the Doomseeker tool to conveniently find multiplayer servers. It's packaged as [doomseeker](https://aur.archlinux.org/packages/doomseeker/) (AUR) on the AUR.

### Editors

There exist a number of editors to manipulate the data in Doom WADs in order to create maps, weapons, and even whole games using the Doom engine.

#### SLADE

[SLADE](https://slade.mancubus.net/index.php) is a WAD inspector, allowing users to see and modify the data lumps within, such as textures, sprites, scripts and info lumps. It also comes with a built-in map editor. Install the [slade](https://aur.archlinux.org/packages/slade/) (AUR) package to install SLADE3.

#### Ultimate Doom Builder

Specifically a map editor, [Ultimate Doom Builder](https://github.com/UltimateDoomBuilder/UltimateDoomBuilder) is written in [.NET](NET.md), and is the de-facto standard for creating Doom maps. Install [ultimate-doom-builder-git](https://aur.archlinux.org/packages/ultimate-doom-builder-git/) (AUR).

#### DoomTools

[DoomTools](https://mtrop.github.io/DoomTools/) is a suite of utilities written in Java that assist in creating modifications for Doom engine games. Most notable are DoomMake, which allows building mods in CMake-like fashion, and DECOHack, which simplifies creating DeHackEd patches by using domain-specific language. DoomTools are available by installing [doomtools-bin](https://aur.archlinux.org/packages/doomtools-bin/) (AUR)

#### Eureka

Eureka is another map editor for Doom. It's available from the AUR as [eureka](https://aur.archlinux.org/packages/eureka/) (AUR).

### Node builders

> **Note:** It's worth noting that as a player you don't need to worry about these, unless you are authoring your own WADs.

The original vanilla Doom engine as well as certain source ports require that custom WADs include a section (also known as *a lump*) that contains *nodes*. However, ZDoom-based source ports (including GZDoom) can build them on demand and they don't require that a WAD comes with them pre-generated. More information on nodes can be read at [Doom Wiki](https://doomwiki.org/wiki/Node) and [ZDoom Wiki](https://zdoom.org/wiki/Node).

As an example of a node builder is [zdbsp](https://aur.archlinux.org/packages/zdbsp/) (AUR), and it's available from the AUR. However, several others exists as well.

## Configuration

Most Doom maps and mods will require a Doom or Doom 2 IWAD to work. Many modern source ports will look for WAD files in `/usr/share/games/doom`. You may override this path by setting `DOOMWADDIR` environment variable.

### GZDoom

The base GZDoom config file is located under `~/.config/gzdoom/gzdoom.ini`.

To add the directory containing your IWADs so that GZDoom can see it, add the following to the config file underneath `[IWADSearch.Directories]`:

`Path=<path>`,

where `<path>` is the path to where your IWADs are.

## Troubleshooting

A good resource for troubleshooting GZDoom is the [ZDoom Wiki](https://zdoom.org/wiki/). It also has good resources on mapping, scripting, and other information when creating for Doom. You can find a lot of information on Doom games at the community [Doom Wiki](https://doomwiki.org/wiki/Entryway). You can also ask questions on the [Doom World forums](https://www.doomworld.com).
