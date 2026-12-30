---
title: "Streamlink"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Streamlink"
license: "GFDL-1.3-or-later"
categories: ["Streaming", "Download utilities"]
revision: 858514
updated: "2025-12-22"
---

# Streamlink

[Streamlink](https://github.com/streamlink/streamlink) is a command-line utility written in [Python](Python.md) which allows you to watch online video streams in popular video players, such as [VLC](VLC_media_player.md), [MPlayer](MPlayer.md) or [mpv](Mpv.md); see [Player compatibility](https://streamlink.github.io/players.html#player-compatibility) for the full list.

This project was forked from [Livestreamer](https://github.com/chrippa/livestreamer), which is no longer maintained.

Support for various streaming services is provided by plugins, which can be easily added if needed. A lot of popular video streaming services are supported out of the box, including Dailymotion, Livestream, Twitch, UStream, YouTube Live and many more; see [Plugins](https://streamlink.github.io/plugins.html) for the full list.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [streamlink](https://archlinux.org/packages/?name=streamlink) package.

## Usage

The package provides a *streamlink* command-line utility, which is quite easy to use:

```
$ streamlink -p your_player url stream
```

- `your_player` - name of executable of your media player, for example, `vlc`. You can also specify a full path if needed: `/usr/bin/vlc`. By default, VLC will be used if it can be found in its default location.
- `url` - URL address of a stream. Usually, the protocol of http(s) URLs can be omitted (https://), depending on the implementation of the plugin being used.
- `stream` - stream to play by given URL. Primarily, you can select the video quality with this option. Use `best` for highest and `worst` for lowest quality available. Specific plugins may have additional quality options. If it is not provided, a list of all currently available streams will be displayed.

For example:

```
$ streamlink -p mpv dailymotion.com/embed/video/x1b1h6o worst
```

See [streamlink(1)](https://man.archlinux.org/man/streamlink.1) for the full list of available options.

To save a stream to your HDD

```
$ streamlink -o ~/$current_time.m2t "STREAM URL" best,high
```

### Twitch

```
$ streamlink -p player twitch.tv/name_of_channel quality
```

For example:

```
 $ streamlink -p vlc twitch.tv/archlinux medium
```

Available quality options may include (depending on the source quality): `audio_only`, `160p` (`worst`), `360p`, `480p`, `720p60`, and `1080p60` (`best`).

## See also

- [Streamlink repository on GitHub](https://github.com/streamlink/streamlink)
- [Streamlink documentation](https://streamlink.github.io/)
