---
title: "DOSBox"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/DOSBox"
license: "GFDL-1.3-or-later"
categories: ["Emulation", "Gaming"]
revision: 859111
updated: "2025-12-28"
---

# DOSBox

**Related articles**

- [Wine](Wine.md)
- [Proton](Steam.md#proton-steam-play)
- [Video game platform emulators](Video_game_platform_emulators.md)

[DOSBox](https://www.dosbox.com/) is an x86 PC DOS-emulator for running old DOS games or programs.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [dosbox](https://archlinux.org/packages/?name=dosbox) package. DOSBox has not seen a new release since 2019, you may want to try the [dosbox-svn](https://aur.archlinux.org/packages/dosbox-svn/) (AUR) development version. Alternatively, two forks can be installed:

- [dosbox-staging](https://aur.archlinux.org/packages/dosbox-staging/) (AUR) aims to modernize the codebase (and [some distributions](https://src.fedoraproject.org/rpms/dosbox) ship it as the default)
- [dosbox-x](https://aur.archlinux.org/packages/dosbox-x/) (AUR) tries to emulate hardware much more accurately

## Configuration

No initial configuration is needed, however the official DOSBox manual refers to a configuration file named `dosbox.conf`. By default that file exists in your `~/.dosbox` folder.

You can also make a new configuration file on a per-application basis by copying `dosbox.conf` from `~/.dosbox` to the directory where your DOS app resides and modifying the settings accordingly. You can also create a configuration file automatically: simply run `dosbox` without any parameters inside your desired application's folder:

```
$ dosbox
```

Then at the DOS prompt, type:

```
Z:\> config -wc dosbox.conf
```

The configuration file `dosbox.conf` will then be saved in the current directory. Go in a change whatever settings you need.

The configuration options are described in the official [DOSBox wiki](https://www.dosbox.com/wiki/Dosbox.conf).

## Usage

A simple way to run DOSBox is to place your DOS game (or its setup files) into a directory and then run `dosbox` with the directory path appended. For example:

```
$ dosbox ./game-folder/
```

You should now have a DOS prompt whose working directory is the one specified above. From there, you can execute the desired programs:

```
C:\> SETUP.EXE
```

## Tips and tricks

### Free DOSBox focus

If DOSBox traps your focus, use `Ctrl+F10` to free it.

### Play music in DOS games

To play music, some DOS games require a [MIDI](MIDI.md) synthesizer which DOSBox does not emulate. However, DOSBox can use one if it is available. A software synthesizer such as [FluidSynth](FluidSynth.md) or [Timidity](Timidity++.md) can be used if your computer does not have a hardware synthesizer.

## See also

- [The official DOSBox website](https://www.dosbox.com)
- [DOSGames.com](https://www.dosgames.com) - large repository of DOS games.
- [Abandonia](http://www.abandonia.com) - large repository of old and abandoned DOS games.
