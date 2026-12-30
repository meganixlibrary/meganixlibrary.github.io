---
title: "Zoom Meetings"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Zoom_Meetings"
license: "GFDL-1.3-or-later"
categories: ["Voice over IP"]
revision: 846949
updated: "2025-09-16"
---

# Zoom Meetings

**Related articles**

- [Jitsi-meet](Jitsi-meet.md)
- [List of applications/Internet#Other IM clients](List_of_applications/Internet/communication.md#other-im-clients)

[Zoom Meetings](https://en.wikipedia.org/wiki/Zoom_%28software%29) (commonly shortened to Zoom) is a proprietary, cross-platform, cloud-based video conferencing platform.

## Installation

Preferably, [install](Help/Reading.md#installation-of-packages) [zoom](https://aur.archlinux.org/packages/zoom/) (AUR), since the files from the website will not allow self-updating.

## Tips and tricks

> **This article or section needs expansion.** **Reason:** Show how to harden zoom with [bubblewrap](Bubblewrap.md). (Discuss in [Talk:Zoom Meetings](https://wiki.archlinux.org/title/Talk:Zoom_Meetings))

> **Note:** The [xf86-video-intel](https://archlinux.org/packages/?name=xf86-video-intel) driver (now considered deprecated) can cause screen share flicker on Intel's integrated GPUs. See [Intel graphics](Intel_graphics.md) for the deprecation info.

### Virtual backgrounds

Zoom saves the default virtual backgrounds to `~/.zoom/data/VirtualBkgnd_Default` and the custom virtual backgrounds to `~/.zoom/data/VirtualBkgnd_Custom`.

### Logs

Zoom saves the logs to `/home/user/.zoom/logs/zoom_stdout_stderr.log`.

### Use system theme

> **Note:** This can lead to a lot of bugs.

[Edit](Help/Reading.md#append-add-create-edit) `~/.config/zoomus.conf` and change the value of `useSystemTheme` to `true`, then restart zoom.

### Disable Zoom mini window

Zoom's "Mini Window" feature allows to minimize the Zoom video, but keep it on top as an overlay. To disable it:

[Edit](Help/Reading.md#append-add-create-edit) `~/.config/zoomus.conf` and change the value of `enableMiniWindow` to `false`, then restart zoom.

### Increase interface size

Set `QT_SCALE_FACTOR=2` [environment variable](Environment_variables.md) before launching Zoom (see [HiDPI#Qt 5](HiDPI.md#qt-5)). Otherwise, the embedded "Schedule" panel will not be scaled correctly.

### Disable ZoomWebviewHost

You can disable ZoomWebviewHost by setting `disableCef=true` in `~/.config/zoomus.conf` if you want to to save RAM. It disables some features such as whiteboard.

### Running on Wayland without Xwayland

You need to set `xwayland=false` in `~/.config/zoomus.conf` if you do not use Xwayland. The `ZoomWebviewHost` process may stop with 0MB memory without Xwayland.

### Screen share

#### Wayland

To share your screen on Wayland, [install](Help/Reading.md#installation-of-packages) the required packages for [WebRTC screen sharing](PipeWire.md#webrtc-screen-sharing), edit `~/.config/zoomus.conf` and make sure the value `enableWaylandShare` is set to `true`, if not, then restart zoom.

There are reports that even with all the dependencies in place Zoom will still not use pipewire for screen capture. In this situation [manually configuring Zoom to use Pipewire has been reported to work](https://community.zoom.com/t5/Meetings/Screen-Sharing-Broken-with-5-14-10-on-Linux-KDE-Plasma-Wayland/m-p/126522/highlight/true#M72056). This can be done as follows:

1. Start the desktop client and go to Settings->Share Screen
2. Click Advanced
3. Change the Screen capture mode to Pipewire (as opposed to Automatic)

#### Xorg

To enable screen share on Xorg, you must change the session type to `X11` (i.e. set the `XDG_SESSION_TYPE=X11` [environment variable](Environment_variables.md)). Depending on how you start your graphical session, this value might not be set by default.

## Joining meetings in the browser

If you want to avoid the Zoom binary entirely, a reasonable alternative is the [Zoom web client](https://support.zoom.us/hc/en-us/articles/214629443-Getting-started-with-the-Zoom-web-client). While the web client [is not fully on par with all the features offered by the client binary](https://support.zoom.us/hc/en-us/articles/360027397692), it offers a smooth and stable experience, and does raise fewer security concerns than installing a proprietary binary.

If the original meeting URL is `https://<subdomain>.zoom.us/j/meeting_id?pwd=password`, the web client can be accessed via the URL `https://<subdomain>.zoom.us/wc/join/meeting_id?pwd=password`.

### "Redirector" browser extension

In [Firefox](Firefox.md), [Chromium](Chromium.md), and [Opera](List_of_applications/Internet/web-browsers.md#proprietary-chromium-spin-offs), it is possible to use the [Redirector extension](https://einaregilsson.com/redirector/) to rewrite the URL automatically. Create a rule as follows:

- Description: Zoom web client
- Example URL: `https://sub.zoom.us/j/123456?pwd=pass`
- Include pattern: `*//*.zoom.us/j/*`
- Redirect to: `$1//$2.zoom.us/wc/join/$3`
- Pattern type: Wildcard
