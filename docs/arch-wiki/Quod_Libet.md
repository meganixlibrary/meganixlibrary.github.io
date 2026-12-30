---
title: "Quod Libet"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Quod_Libet"
license: "GFDL-1.3-or-later"
categories: ["Music"]
revision: 806262
updated: "2024-04-17"
---

# Quod Libet

[Quod Libet](https://quodlibet.readthedocs.io/) is a music player written in [Python](Python.md) and based on [GTK](GTK.md), extendable using native or user plugins, and supporting a lot of audio formats using [GStreamer](GStreamer.md) as backend. It supports [ReplayGain](https://en.wikipedia.org/wiki/ReplayGain), reading and writing tags, displaying album arts and lyrics, filtering library based on regular expressions, and more.

The Quod Libet project provides 3 commands:

- **[quodlibet(1)](https://man.archlinux.org/man/quodlibet.1)**: The player and library manager, supporting a CLI.
- **[exfalso(1)](https://man.archlinux.org/man/exfalso.1)**: The graphical tag manager.
- **[operon(1)](https://man.archlinux.org/man/operon.1)**: The command-line tag manager.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [quodlibet](https://archlinux.org/packages/?name=quodlibet) package.

### Extending decoding capabilities

Quod Libet can benefit from [Libav-based](FFmpeg.md) codecs through [GStreamer](GStreamer.md) (*e.g.* to decode [Monkey's Audio (APE)](https://en.wikipedia.org/wiki/Monkey%27s_Audio) files). To enable this, install the [gst-libav](https://archlinux.org/packages/?name=gst-libav) package and restart the audio player.

### Extending plugins list

Quod Libet can benefit from some [GStreamer's plugins](https://gstreamer.freedesktop.org/documentation/plugins_doc.html?gi-language=c) (*e.g.* to compute [ReplayGain](https://en.wikipedia.org/wiki/ReplayGain) information). To make them available in the Quod Libet's plugins list, install the [gst-plugins-good](https://archlinux.org/packages/?name=gst-plugins-good) package and restart the audio player.

## Configuration

### Configuring the player core

In the menu, go to *File* and then *Preferences*. From here, you can configure the library path, enable ReplayGain, and configure the player layout.

### Enabling plugins

The default preferences of the player are not exhaustive. A more advanced configuration is done via plugins. To enable them, in the menu, go to *File > Plugins*, and enable the desired plugins.

Here is a list of interesting plugins:

- **Alternative progress bar**: Display a progress bar at the top of the window.
- **Waveform search bar**: Display a waveform progress bar instead of a simple bar.
- **Change theme**: Configure the interface theme.
- **ReplayGain**: Add a button in contextual menu to compute ReplayGain information for selected files.
- **Information overlay**: Add an OSD during title change.
- **D-BUS MPRIS support**: Add MPRIS support through D-BUS allowing to control the media player using keyboard multimedia keys.
- **Display lyrics**: Add a panel at the right of the display to show embedded lyrics.

## Plugins

### ReplayGain

[ReplayGain](https://en.wikipedia.org/wiki/ReplayGain) is disabled by default on Quod Libet. You must enable it in the preferences so that the volume of tracks will be adjusted at runtime based on ReplayGain tags.

Quod Libet is able to compute ReplayGain information and store it in the tags of audio files. It relies on the [GStreamer's rganalysis](https://gstreamer.freedesktop.org/documentation/replaygain/rganalysis.html?gi-language=c) plugin. To do so:

- Ensure GStreamer's plugins are installed through the [gst-plugins-good](https://archlinux.org/packages/?name=gst-plugins-good) package.
- Enable the ReplayGain plugin, right click on a file, go to *Plugins* and click on *ReplayGain*.

### External control

Quod Libet can be controlled programmatically using [MPRIS](MPRIS.md) through [D-Bus](D-Bus.md). To do so, enable the *D-BUS MPRIS support* plugin. It allows control using multimedia keys and terminal.

The following demonstrate some examples of player control using the terminal.

**Set the playback volume to 50%**

```
$ dbus-send --dest=org.mpris.MediaPlayer2.quodlibet --print-reply /org/mpris/MediaPlayer2 org.freedesktop.DBus.Properties.Set string:org.mpris.MediaPlayer2.Player string:Volume variant:double:0.5
```

**Control playback action**

```
$ dbus-send --dest=org.mpris.MediaPlayer2.quodlibet --print-reply /org/mpris/MediaPlayer2 org.mpris.MediaPlayer2.Player.Next
```

Instead of *Next*, you can use one of the following actions: *Pause*, *Play*, *Previous*, *Stop*.

### Media server

Quod Libet can act as a media server using [Music Player Daemon](Music_Player_Daemon.md) or [Rygel](Rygel.md) as backends. To select and use one of them, enable the correspond plugins in the preferences.

## Troubleshooting

### Multimedia keys do not work

Multimedia keys work using the [MPRIS](MPRIS.md) interface. This interface has to be enabled in the plugins of Quod Libet to make them work.

### Interface freeze when title changes

Enabling a buggy plugin or too many sane plugins can sometimes leads to poor performance. Disable plugins until the freeze disappear, such that you can identify the faulty plugin. For instance, the *Waveform search bar* is known to cause some lags for low-end systems.

## See also

- [Wikipedia page](https://en.wikipedia.org/wiki/Quod_Libet_%28software%29)
- [GitHub repository](https://github.com/quodlibet/quodlibet/)
- [Official website](https://quodlibet.readthedocs.io/)
