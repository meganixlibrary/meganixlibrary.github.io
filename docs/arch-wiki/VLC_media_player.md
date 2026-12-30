---
title: "VLC media player"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/VLC_media_player"
license: "GFDL-1.3-or-later"
aliases: ["VLC"]
categories: ["Video", "Audio", "Streaming"]
revision: 886690
updated: "2026-10-03"
---

# VLC media player

From the project [home page](https://www.videolan.org/vlc/):

VLC is a free and open source cross-platform multimedia player and framework that plays most multimedia files as well as DVD, Audio CD, VCD, and various streaming protocols.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [vlc](https://archlinux.org/packages/?name=vlc) [split package](https://wiki.archlinux.org/title/PKGBUILD#pkgbase), which requires installation of additional packages from a subset of VLC plugins:

- [vlc-plugins-base](https://archlinux.org/packages/?name=vlc-plugins-base) — Provides the essential set of basic plugins.
- [vlc-plugins-extra](https://archlinux.org/packages/?name=vlc-plugins-extra) — Provides some additional plugins, including: [FFmpeg](FFmpeg.md) audio and video decoder with H.264/AVC and H.265/HEVC encoders; [VA-API](Hardware_video_acceleration.md) video decoder; MPEG Transport Stream demuxer; MPEG I/II video decoder and playback of DVDs and Audio CDs.
- [vlc-plugins-visualization](https://archlinux.org/packages/?name=vlc-plugins-visualization) — Provides some audio visualization plugins, including Goom and [ProjectM](ProjectM.md) effects.
- [vlc-plugins-all](https://archlinux.org/packages/?name=vlc-plugins-all) — Provides all available plugins, including the aforementioned ones and [FluidSynth](FluidSynth.md) MIDI synthesizer.

> **Tip:** In order to install plugins individually, [query the package database](https://wiki.archlinux.org/title/Pacman#Querying_package_databases) for `vlc-plugin` to get a list of available plugins.

Alternative frontends:

- [vlc-cli](https://archlinux.org/packages/?name=vlc-cli) — For the CLI interface (run with `cvlc` or `rvlc`).
- [vlc-gui-ncurses](https://archlinux.org/packages/?name=vlc-gui-ncurses) — For the ncurses TUI (run with `nvlc`). See [the documentation](https://wiki.videolan.org/Documentation:Modules/ncurses/) for details.
- [vlc-gui-skins2](https://archlinux.org/packages/?name=vlc-gui-skins2) — For the skins2 GUI (run with `svlc`). See [#Skins](VLC_media_player.md#skins) for configuration.

## Language

VLC does not offer an option to change language in its *Preferences* menu. But you can use the [LANGUAGE environment variable](Locale.md#language-fallback-locales). For instance, modify the `vlc.desktop` [desktop entry](Desktop_entries.md) to change:

```
Exec=/usr/bin/vlc %U
```

to:

```
Exec=env LANGUAGE=fr /usr/bin/vlc %U
```

to switch VLC interface to French.

## Skins

VLC can be "skinned" for a different look and feel. This feature is provided by [vlc-gui-skins2](https://archlinux.org/packages/?name=vlc-gui-skins2) (run with `svlc`). You can get skins at the [skins website](https://www.videolan.org/vlc/skins.php).

Open up VLC, click *Tools > Preferences*. When the preferences window opens up you should be in the "Interface" tab

Choose the "Use custom skin" radio button, and select the downloaded skin.

Restart VLC for the change to take effect.

## Web interface

Run VLC with the parameter `--extraintf=http` to use both the desktop and web interface. The `--http-host` parameter specifies the address to bind to, which is `localhost` by default. To set a password, use `--http-password`, otherwise VLC will not allow you to log in.

```
$ vlc --extraintf=http --http-host 0.0.0.0 --http-port 8080 --http-password yourpasswordhere
```

To enable the web interface from the graphical interface, navigate to *View > Add Interface > Web Interface*. Set the password via *Tools > Preferences > Show settings: All > Interface > Main interfaces > Lua > Lua HTTP > Password*.

VLC defaults to port `8080`: <http://localhost:8080>

## Tips and tricks

### Twitch.tv streaming over VLC

See [Streamlink#Twitch](Streamlink.md#twitch).

### Playing streamed content from a local DLNA server

If you find that trying to play UPnP/DLNA content (by going to *View > Playlist > Local Network > Universal Plug'n'Play*), that vlc fails to see the DLNA server on the local network, then make sure that the firewall is not blocking port 1900 UDP. It is essential that this port is open in order to play local UPnP/DLNA content.

### Control using hotkeys or cli

Install [openbsd-netcat](https://archlinux.org/packages/?name=openbsd-netcat).

Get script at [the archived CrunchBang forums](https://web.archive.org/web/20150209150507/http://crunchbang.org/forums/viewtopic.php?pid=112035).

Follow instructions in script to setup a socket for VLC.

Either run the script from the command line or register the script with keyboard shortcuts through your desktop.

Alternatively, you can use [MPRIS](MPRIS.md) to interact with VLC.

It is also possible to start *vlc* with an ncurses interface:

```
$ vlc -I ncurses
```

see the [documentation](https://wiki.videolan.org/Documentation:Modules/ncurses/) for more information

### Preventing multiple instances

By default, VLC opens a new instance of the program every time it is launched with one or more files. This can be annoying if you use VLC to play something like your music collection. You can open multiple files at once by selecting them in the file manager, or disable this behavior from the menu: check *Tools > Preferences (set “Show settings” to “Simple”) > Interface > Playlist and Instances > Allow only one instance*, and also check *Enqueue items into playlist in one instance mode* which keeps current file playing and adds any newly opened files to the current playlist.

There is also an option called *Use only one instance when started from file manager* — when this is enabled, all files opened via the file manager will be played in a single instance. The *Enqueue items into playlist in one instance mode* option still applies.

> **Note:** There is a current [bug](https://code.videolan.org/videolan/vlc/-/issues/28077) in VLC: if you enable *Use only one instance when started from file manager* without enabling *Allow only one instance*, you will not be able to (un)check the *Enqueue items into playlist in one instance mode* option.

### Hardware video acceleration

See [Hardware video acceleration](Hardware_video_acceleration.md).

VLC automatically tries to use an available API, but you can override it by going to *Tools > Preferences > Input & Codecs* and choosing the suitable option under *Hardware-accelerated decoding*, e.g. `Video Acceleration (VA) API` for VA-API or `Video Decode and Presentation API for Unix (VDPAU)` for VDPAU.

### systemd service

VLC's web interface can be started from systemd. First, you need to create a default user:

```
# useradd -c "VLC daemon" -d / -G audio -M -p \! -r -s /usr/bin/nologin -U vlcd
```

Now create the systemd service file:

`/etc/systemd/system/vlc.service`
```
[Unit]
Description=VideoOnLAN Service
After=network.target

[Service]
Type=forking
User=vlcd
ExecStart=/usr/bin/vlc --daemon --syslog -I http --http-port 8090 --http-password password
Restart=on-abort

[Install]
WantedBy=multi-user.target
```

[Start](Help/Reading.md#control-of-systemd-units) and [enable](Help/Reading.md#control-of-systemd-units) `vlc.service`. Log in to http://*yourmachine*:8090/ with no username and with the password you put in the service file.

### Chromecast support

Starting with 3.0 release (*Vetinari* branch), VLC can stream to Chromecast devices on the same network.

Install packages:

- [vlc-plugin-chromecast](https://archlinux.org/packages/?name=vlc-plugin-chromecast)
- [libmicrodns](https://archlinux.org/packages/?name=libmicrodns) - VLC can find the Chromecast device and it shows up in *Playback > Renderer* menu

Then, edit the file `/etc/nsswitch.conf` and change the `hosts` line to include `mdns_minimal [NOTFOUND=return]` before `resolve` and `dns`:

```
hosts: ... mdns_minimal [NOTFOUND=return] resolve [!UNAVAIL=return] dns ...
```

> **Note:**
> - If you experience slowdowns in resolving `.local` hosts try to use `mdns4_minimal` instead of `mdns_minimal`.
> - Look towards [avahi](Avahi.md) for more information.

### Pause click plugin

Install [vlc-pause-click-plugin](https://aur.archlinux.org/packages/vlc-pause-click-plugin/) (AUR), which allows you to click on the video inside VLC's window, and it will be paused or resumed. It is a commonly expected behavior.

It is not activated after installation, you need to manually enable it in settings as described in <https://github.com/nurupo/vlc-pause-click-plugin#usage>.

### Stream from V4L2 AV capture device

For example, live streaming from an USB webcam or from an USB HDMI capture device.

Find the V4L2 device's video device node:

`$ v4l2-ctl --list-devices`
```
HDMI Capture: HDMI Capture (usb-0000:07:00.1-2):
	/dev/video2
	/dev/video3
	/dev/media1
```

Usually this is the first listed `/dev/video*` node, here `/dev/video2`.

Then, find the name of the capture device's PulseAudio source:

`$ pactl list short sources | grep --invert-match --regexp=.monitor`
```
(...some devices omitted...)
8750	alsa_input.usb-XF_HDMI_Capture_20000130041415-02.iec958-stereo	PipeWire	s16le 2ch 48000Hz	SUSPENDED
```

That name would here be `alsa_input.usb-XF_HDMI_Capture_20000130041415-02.iec958-stereo`.

#### Using the graphical user interface

Now open VLC media player and in the menu bar at the top select *Media > Open Capture Device...*

In the *Device Selection* section, choose `/dev/video2` as *Video device name*. Leave *Audio device name* empty.¹

At the bottom left check the *Show more options* checkbox. An *Edit Options* text field should become visible. In this text field, append at the end, separated with a blank:

```
:input-slave=pulse://alsa_input.usb-XF_HDMI_Capture_20000130041415-02.iec958-stereo
```

Then click the *Play* button.

¹ This is because this input only offers and accepts [ALSA](Advanced_Linux_Sound_Architecture.md) devices, which VLC usually cannot access because they are already in exclusive use by [PipeWire](PipeWire.md) or [PulseAudio](PulseAudio.md).

#### From the command line

Alternatively, run VLC media player from the command line with this command:

```
$ vlc --v4l2-standard= --live-caching=300 --input-slave=pulse://alsa_input.usb-XF_HDMI_Capture_20000130041415-02.iec958-stereo -- v4l2:///dev/video2
```

## Troubleshooting

### Video broken or other issue after upgrade

Now and then VLC will have some issues with configuration even in minor releases. Before making bug reports, remove or rename your configuration located at `~/.config/vlc` and confirm whether the issue is still there.

If using a ffmpeg variant from the AUR, be sure that you have upgraded it as well. Pacman will not upgrade it when necessary and a mismatch will break VLC.

### Segmentation fault

#### Fault when initiating VLC

When starting VLC you can get a segfault, and ruling out general factors such as [Microcode](Microcode.md), a possible workaround to this is running the following:

```
# /usr/lib/vlc/vlc-cache-gen /usr/lib/vlc/plugins
```

Then reinstall VLC.

#### Fault when playing a video

If VLC can open and play audio files, but closes when you play a video with a segfault, then [Hardware video acceleration](Hardware_video_acceleration.md) was wrongly configured, making VLC unable to refer to graphics devices. It occurs especially when you are using different graphic cards on one computer.

### Missing icons in dropdown menus

This can happen under XFCE, there will be no more icons in dropdown menus, like the PCI card icon.

Execute these commands to reactivate these icons:

```
$ gconftool-2 --type boolean --set /desktop/gnome/interface/buttons_have_icons true
$ gconftool-2 --type boolean --set /desktop/gnome/interface/menus_have_icons true
```

### Failed to open VDPAU backend

See [Hardware video acceleration#Failed to open VDPAU backend](Hardware_video_acceleration.md#failed-to-open-vdpau-backend).

Since your system probably does not support VDPAU you should tell VLC to use VA-API instead, see [#Hardware video acceleration](VLC_media_player.md#hardware-video-acceleration).

### VLC fails to open a second time after closing

> **The factual accuracy of this article or section is disputed.** **Reason:** The two statements in this wiki page – "VLC automatically tries to use an available API" ([#Hardware video acceleration](VLC_media_player.md#hardware-video-acceleration)) and "VLC seems to select VDPAU by default, which is broken for many people" – appear contradictory/inaccurate and need to be verified. (Discuss in [Talk:VLC media player#About hardware video acceleration](https://wiki.archlinux.org/title/Talk:VLC_media_player#About_hardware_video_acceleration))

Manually set VLC to use the VA-API acceleration backend in Settings -> Input/Codecs. VLC seems to select VDPAU by default, which is broken for many people.

### No playback via SFTP of media files names containing spaces

If VLC does not play any videos or audio files over SFTP make sure you have [sshfs](https://archlinux.org/packages/?name=sshfs) installed.

If it refuses to play any media files containing spaces via SFTP and always asks for authentication change the Exec line in the `vlc.desktop` file to:

```
Exec=/usr/bin/vlc --started-from-file %F
```

See [\[1\]](https://bugs.launchpad.net/ubuntu/+source/vlc/+bug/239431/comments/11).

### VLC on iOS/tvOS cannot connect to Arch via SFTP

Due to app store licensing restrictions, VLC's iOS and tvOS apps use an incomplete ssh implementation. [openssh](https://archlinux.org/packages/?name=openssh) needs a config change to be compatible. Create a file `/etc/ssh/sshd_config.d/vlc.conf` with contents:

```
HostKeyAlgorithms +ssh-rsa
KexAlgorithms +diffie-hellman-group16-sha512
```

Then, [reload](Help/Reading.md#control-of-systemd-units) `sshd.service`.

### Cannot open DVD

To be able to play DVDs via *Media > Open Disc*, VLC optional dependencies [vlc-plugin-dvd](https://archlinux.org/packages/?name=vlc-plugin-dvd) and [libdvdcss](https://archlinux.org/packages/?name=libdvdcss) need to be installed.

Other plugins such as [vlc-plugin-dca](https://archlinux.org/packages/?name=vlc-plugin-dca) may be required for certain DVDs. Alternatively, install [vlc-plugins-extra](https://archlinux.org/packages/?name=vlc-plugins-extra), which will install the above two plugins, as well as others.

If you have all of the above packages and still cannot open DVDs, try deleting your `~/.dvdcss` folder. This will force a re-download of your CSS keys, which may fix the problem.

### Cannot open Blu-Ray / Blu-Ray menus do not load

See [Blu-ray#VLC](Blu-ray.md#vlc)

### Media does not load

If some RTP, RTSP, DVB-T streams or Blu-rays look like they are endlessly buffering or silently do not load, without giving an error message in the logs (e.g. IPTV from French FAI Free) install [vlc-plugin-aribb24](https://archlinux.org/packages/?name=vlc-plugin-aribb24).

### Wayland support

[vlc-git](https://aur.archlinux.org/packages/vlc-git/) (AUR) builds with Wayland support by default. Set the `QT_QPA_PLATFORM=wayland` [environment variable](Environment_variables.md) to enable Wayland. See [Wayland#Qt](Wayland.md#qt) for more info.

Note that although the `--enable-wayland` build flag is used in the [vlc](https://archlinux.org/packages/?name=vlc) [PKGBUILD](https://wiki.archlinux.org/title/PKGBUILD) (which [currently uses VLC version 3.0](https://gitlab.archlinux.org/archlinux/packaging/packages/vlc/-/blob/main/PKGBUILD)), [Xwayland](Wayland.md#xwayland) is used anyway, as Wayland support on VLC 3 is broken. Video output in VLC may be cropped or otherwise malformed unless [xorg-xwayland](https://archlinux.org/packages/?name=xorg-xwayland) is installed.

With the following command VLC 3 will start using Wayland:

```
$ env -u DISPLAY vlc
```

This works because VLC 3 checks for the environment variable `DISPLAY` on startup and will use Wayland if it is not set. Globally removing `DISPLAY` from the environment is not recommended, because some older Applications still rely on this variable.

### Failed to connect to RTSP stream

When connection to RTSP stream ends up with the `failed to setup rtsp session` error, [install](Help/Reading.md#installation-of-packages) [vlc-plugin-live555](https://archlinux.org/packages/?name=vlc-plugin-live555).

### Random colors when playing streams with Streamlink

Install the optional dependency [vlc-plugin-aribb24](https://archlinux.org/packages/?name=vlc-plugin-aribb24).

### Unresponsive system when playing HEVC video with AMDGPU

When playing a video encoded with HEVC (H265), users may encounter a total system freeze and are unable to do anything or shutdown.

This can be fixed by changing the settings for *Open GL/GLES hardware converter* to something other than *Automatic* (e.g. *VDPAU OpenGL surface converter* or *VA-API OpenGL surface converter for Wayland*).

See <https://gitlab.freedesktop.org/drm/amd/-/issues/2113#note_1602599>

### Sound disappears briefly after changing playback progress

Set *Tools > Preferences (with “Simple” view) > Audio > Output module"* to the audio server currently in use. (For [PipeWire](PipeWire.md), you need to install [vlc-plugin-pipewire](https://aur.archlinux.org/packages/vlc-plugin-pipewire/) (AUR), otherwise only compatibility layers can be used.)

### VLC not showing subtitles and OSD

Even if you have the plugin to decode subtitles, you will not see them on the screen (and there will not be any error on the Messages/Console), if you are missing the [vlc-plugin-freetype](https://archlinux.org/packages/?name=vlc-plugin-freetype), which is not included in [vlc-plugins-base](https://archlinux.org/packages/?name=vlc-plugins-base) but [vlc-plugins-extra](https://archlinux.org/packages/?name=vlc-plugins-extra).

### "VLC could not identify the audio or video codec" for subtitles in MKV files

If subtitles display fine when loaded from an external file, but embedded subtitles in an MKV file are not recognized, you are more than likely missing the [vlc-plugin-matroska](https://archlinux.org/packages/?name=vlc-plugin-matroska) package, which is not included in [vlc-plugins-base](https://archlinux.org/packages/?name=vlc-plugins-base) but [vlc-plugins-extra](https://archlinux.org/packages/?name=vlc-plugins-extra).

### KDE Plasma does not apply dark theme to VLC

Read the first item of the tip box in [KDE#Themes](KDE/configuration.md#themes).

### Interface scaled too large or blurry

See [HiDPI#Fractional scaling 2](HiDPI.md#fractional-scaling-1).

## See also

- [Wikipedia article](https://en.wikipedia.org/wiki/VLC_media_player)
- [List of applications/Multimedia](List_of_applications/Multimedia.md)
- [VLC homepage](https://www.videolan.org/vlc/)
- [playerctl](https://github.com/acrisci/playerctl): A command-line utility and library for controlling media players
- [Control VLC via a browser](https://wiki.videolan.org/Control_VLC_via_a_browser)
