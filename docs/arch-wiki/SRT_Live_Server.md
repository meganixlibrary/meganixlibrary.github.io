---
title: "SRT Live Server"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/SRT_Live_Server"
license: "GFDL-1.3-or-later"
categories: ["Multimedia", "Streaming"]
revision: 794012
updated: "2023-12-07"
---

# SRT Live Server

**Related articles**

- [FFmpeg#Screen capture](FFmpeg.md#screen-capture)

From the [SLS README](https://github.com/Edward-Wu/srt-live-server):

SRT Live Server (SLS) is an open source live streaming server for low latency based on [Secure Reliable Tranport (SRT)](https://en.wikipedia.org/wiki/Secure_Reliable_Transport). Normally, the latency of transport by SLS is less than 1 second in internet.

> **Tip:** If you want to setup a simple one-to-one SRT stream, you can directly use upstream's `srt-live-transmit` tool from [srt](https://archlinux.org/packages/?name=srt), as it currently offers more features (e.g. encryption). See [\[1\]](https://github.com/Haivision/srt/blob/master/docs/apps/srt-live-transmit.md)

## Installation

[Install](Help/Reading.md#installation-of-packages) [srt-live-server](https://aur.archlinux.org/packages/srt-live-server/) (AUR).

## Configuration

The default configuration file is `/etc/sls.conf`, edit it to your liking or provide your own. For information on configuration directives [see the upstream wiki page](https://github.com/Edward-Wu/srt-live-server/wiki/Directives).

## Running the server

To run the server you need to provide a configuration file with the `-c` option. To use the default:

```
$ sls -c /etc/sls.conf
```

## Streaming to the server

You can use any solution that can output media in the SRT protocol.

> **Note:** SLS only supports MPEG-TS format streaming.

### Using slc

`slc` is a client part of the [srt-live-server](https://aur.archlinux.org/packages/srt-live-server/) (AUR) package and can be used to push a MPEG-TS formatted file to the server:

```
$ slc -r srt://your.sls.ip:8080?streamid=uplive.sls.com/live/test -i filename
```

### Using FFmpeg

You may use [FFmpeg](FFmpeg.md) for streaming media to the server by using it as an output file. For example to stream your screen with the [x11grab](https://www.ffmpeg.org/ffmpeg-devices.html#x11grab) and [ALSA](https://www.ffmpeg.org/ffmpeg-devices.html#alsa-1) virtual devices:

```
$ ffmpeg -f x11grab -framerate 30 -i $DISPLAY -f alsa -i default -c:v libx264 -preset ultrafast -c:a aac -flush_packets 0 -f mpegts "srt://your.sls.ip:8080?streamid=uplive.sls.com/live/test"
```

### Using Open Broadcaster Software

[Open Broadcaster Software](Open_Broadcaster_Software.md) supports the SRT protocol to publish stream when version is later than v25.0. You can stream to a *Custom Service* option by setting the URL to your SLS instance (i.e. `srt://your.sls.ip:8080?streamid=uplive.sls.com/live/test`)

## Consuming the stream

On the client side you can use your favorite client that supports the SRT protocol. Here are a couple examples.

### Using slc

The provided client `slc` can be used to save the stream to a file:

```
$ slc -r srt://your.sls.ip:8080?streamid=live.sls.com/live/test -o filename
```

### Using FFmpeg

You may use `ffplay` from [ffmpeg](https://archlinux.org/packages/?name=ffmpeg) to play the stream:

```
$ ffplay -fflags nobuffer -i "srt://your.sls.ip:8080?streamid=live.sls.com/live/test"
```

### Using Open Broadcaster Software

You can use OBS Studio with a *Media Source* by pointing to the URL of the server. Add a new *Media Source*, untick the *Local file* option and set the URL (i.e. `srt://your.sls.ip:8080?streamid=uplive.sls.com/live/test`) in the *Input* field of the *Properties* dialog.
