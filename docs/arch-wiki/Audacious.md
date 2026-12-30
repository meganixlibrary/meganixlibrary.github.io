---
title: "Audacious"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Audacious"
license: "GFDL-1.3-or-later"
categories: ["Music"]
revision: 737804
updated: "2022-07-15"
---

# Audacious

[Audacious](https://audacious-media-player.org/) is a free and advanced audio player. It is focused on audio quality and supports a wide variety of audio codecs, and is easily extensible through third-party plugins.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [audacious](https://archlinux.org/packages/?name=audacious) package.

## Configuration

### Plugins

#### AMIDI-Plug (MIDI Player)

To play MIDI and RMI files, it is required to install the [fluidsynth](https://archlinux.org/packages/?name=fluidsynth) package, and also install the sound font files, both [freepats-general-midi](https://archlinux.org/packages/?name=freepats-general-midi) and [soundfont-fluid](https://archlinux.org/packages/?name=soundfont-fluid). No further configuration is required on the fluidsynth package, but for additional functionality check the [FluidSynth](FluidSynth.md) instructions.

Afterwards, the plugin will be enabled, and in the plugin configuration panel (File, Settings ..., Plugins pane, Input tab, select AMIDI-Plug (MIDI Player)) add the installed sound font files one at a time (Extension `.sf2`) to the SoundFont dialog, they are located at `/usr/share/soundfonts/`.

## Tips and tricks

### Audtool

Audacious is shipped with a powerful management tool called Audtool which could be used to retrieve information or to control the player.

For example, to retrieve the current song's title or artist, issue the following commands:

```
$ audtool current-song
$ audtool current-song-tuple-data artist
```

There are also functions to control playback, manipulate the playlist, equalizer and main window. See [audtool(1)](https://man.archlinux.org/man/audtool.1) for the whole list of options.

### Winamp

To add classic Winamp skins to Audacious, just copy them to either `~/.local/share/audacious/Skins/` (user only) or `/usr/share/audacious/Skins/` (system wide), then select them from the *Skinned Interface* tab in *Preferences*. Alternatively drag the skin file directly into the list view of available skins.

## Troubleshooting

### Audacious starts instead of file manager

See [File manager functionality#Directories are not opened in the file manager](File_manager_functionality.md#directories-are-not-opened-in-the-file-manager).

## See also

- [Audacious official site](https://audacious-media-player.org/)
