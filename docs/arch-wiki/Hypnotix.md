---
title: "Hypnotix"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Hypnotix"
license: "GFDL-1.3-or-later"
categories: ["Multimedia"]
revision: 872282
updated: "2026-04-27"
---

# Hypnotix

> **This article or section is a candidate for merging with [List of applications/Multimedia#mpv-based](List_of_applications/Multimedia/video.md#mpv-based).** **Notes:** Too short to deserve a dedicated page. (Discuss in [Talk:Hypnotix](https://wiki.archlinux.org/title/Talk:Hypnotix))

**Related articles**

- [Streaming media](List_of_applications/Multimedia/media-servers.md)
- [mpv](Mpv.md)

Hypnotix is an open-source IPTV streaming application with support for live TV channels, movies, and series. Originally developed by the Linux Mint team, it uses [mpv](Mpv.md) as its playback engine. By default, it includes a free IPTV provider (Free-TV) with channels from around the world.

## Installation

To use Hypnotix, [install](Help/Reading.md#installation-of-packages) the [hypnotix](https://archlinux.org/packages/?name=hypnotix) package.

## Configuration

When launching Hypnotix for the first time, the "Free-TV" provider will appear automatically. To add your own services, follow these steps:

1. Click on the *Providers* icon (the list icon in the top bar).
2. Select *Add a new provider*.
3. Enter the details according to your service:
   - *Name:* An identifier for your list.
   - *Type:* M3U URL (remote list), Local M3U (file on disk), or Xtream API (services with username/password).
   - *URL/Path:* The address of your channel list.

## Troubleshooting

### Black screen or playback error

> **The factual accuracy of this article or section is disputed.** **Reason:** There is no link between [mpv](Mpv.md) and [Gstreamer](GStreamer.md), the backend for [mpv](https://archlinux.org/packages/?name=mpv) is [ffmpeg](https://archlinux.org/packages/?name=ffmpeg). (Discuss in [Talk:Hypnotix](https://wiki.archlinux.org/title/Talk:Hypnotix))

If channels do not load or show a black screen, it is usually due to missing video codecs. Verify that you have the [gst-plugins-good](https://archlinux.org/packages/?name=gst-plugins-good) and [gst-plugins-bad](https://archlinux.org/packages/?name=gst-plugins-bad) package groups installed.

If you are using an NVIDIA graphics card, ensure that hardware acceleration is correctly configured for MPV. Refer to the [Hardware video acceleration](Hardware_video_acceleration.md) page for further details.

## See also

- [Official GitHub repository](https://github.com/linuxmint/hypnotix)
- [Default free-to-air channel provider](https://github.com/Free-TV/IPTV)
