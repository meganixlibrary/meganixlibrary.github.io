---
title: "MPRIS"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/MPRIS"
license: "GFDL-1.3-or-later"
categories: ["Multimedia"]
revision: 877401
updated: "2026-05-31"
---

# MPRIS

[MPRIS](https://specifications.freedesktop.org/mpris-spec/latest/) (Media Player Remote Interfacing Specification) is a standard [D-Bus](D-Bus.md) interface which aims to provide a common programmatic API for controlling media players.

It provides a mechanism for discovery, querying and basic playback control of compliant media players, as well as a track list interface which is used to add context to the active media item.

## Supported clients

> **This article or section needs expansion.** **Reason:** You can see [your player of choice](List_of_applications/Multimedia.md) and check if it supports MPRIS with playerctl utility. In case it does, add it to the following list. (Discuss in [Talk:MPRIS](https://wiki.archlinux.org/title/Talk:MPRIS))

- [Audacious](Audacious.md)
- [brave-bin](https://aur.archlinux.org/packages/brave-bin/) (AUR)
- [celluloid](https://archlinux.org/packages/?name=celluloid)
- [Chromium](Chromium.md)
- [clementine](https://aur.archlinux.org/packages/clementine/) (AUR)
- [cmus](Cmus.md)
- [deadbeef](https://aur.archlinux.org/packages/deadbeef/) (AUR)
- [deezer](https://aur.archlinux.org/packages/deezer/) (AUR)
- [dragon](https://archlinux.org/packages/?name=dragon)
- [feishin](https://archlinux.org/packages/?name=feishin)
- [fooyin](https://archlinux.org/packages/?name=fooyin)
- [Firefox](Firefox.md)
- [gmusicbrowser](https://aur.archlinux.org/packages/gmusicbrowser/) (AUR)
- [guayadeque](https://aur.archlinux.org/packages/guayadeque/) (AUR)
- [KDE#KDE Connect](KDE/applications.md#kde-connect)
- [mpv#mpv-mpris](Mpv.md#mpv-mpris)
- [Music Player Daemon/Tips and tricks#MPRIS support](Music_Player_Daemon/Tips_and_tricks.md#mpris-support)
- [ncspot](https://archlinux.org/packages/?name=ncspot)
- [Plasma Browser Integration](https://community.kde.org/Plasma/Browser_Integration)
- [N Music](https://github.com/Enn3Developer/n_music)
- [pear-desktop](https://aur.archlinux.org/packages/pear-desktop/) (AUR) (enable in *Plugins > Shortcuts (MPRIS)*)
- [plattenalbum](https://aur.archlinux.org/packages/plattenalbum/) (AUR)
- [qmmp](https://archlinux.org/packages/?name=qmmp) (enable in *Settings > Plugins*)
- [Quod Libet](Quod_Libet.md)
- [rage](https://archlinux.org/packages/?name=rage)
- [resonance](https://aur.archlinux.org/packages/resonance/) (AUR)
- [smf-dsp-git](https://aur.archlinux.org/packages/smf-dsp-git/) (AUR)
- [Spotify#MPRIS](Spotify.md#mpris)
- [spotify-player](https://archlinux.org/packages/?name=spotify-player)
- [spotube-bin](https://aur.archlinux.org/packages/spotube-bin/) (AUR)
- [strawberry](https://archlinux.org/packages/?name=strawberry)
- [tauon-music-box](https://archlinux.org/packages/?name=tauon-music-box)
- [Telegram](Telegram.md)
- [tidal-hifi-bin](https://aur.archlinux.org/packages/tidal-hifi-bin/) (AUR)
- [tonearm](https://aur.archlinux.org/packages/tonearm/) (AUR)
- [Vermilion](https://github.com/vaxerski/vermilion)
- [VLC](VLC_media_player.md)

## Control utilities

> **Tip:** Create a [key binding](Keyboard_shortcuts.md#customization) for common control commands and multimedia keys such as `XF86AudioPlay`, `XF86AudioPause`, `XF86AudioStop`, `XF86AudioPrev` and `XF86AudioNext`.

### Playerctl

The [playerctl](https://archlinux.org/packages/?name=playerctl) utility provides a command line tool to send commands to MPRIS clients. The most common commands are `play-pause`, `next`, `previous` and `stop`:

```
$ playerctl play-pause
$ playerctl next
$ playerctl previous
$ playerctl stop
```

*playerctl* will send the command to the first player it finds. To select a player manually, use the `--player` option, e.g. `--player=vlc`. For better automation *playerctl* comes with a daemon that keeps track of media player activity and directs commands to the one with most recent activity. You can spawn it into the background with:

```
$ playerctld daemon
```

In order to start *playerctld* when you log in, you may create the following [systemd/User](Systemd/User.md) service:

`~/.config/systemd/user/playerctld.service`
```
[Unit]
Description=Keep track of media player activity

[Service]
Type=oneshot
ExecStart=/usr/bin/playerctld daemon

[Install]
WantedBy=default.target
```

You should then do a [daemon-reload](Help/Reading.md#control-of-systemd-units) before [enabling](Help/Reading.md#control-of-systemd-units) the service with the `--user` flag.

> **Tip:** The [playerctld-systemd-unit](https://aur.archlinux.org/packages/playerctld-systemd-unit/) (AUR) package can be installed instead of manually creating the service.

Additionally, *playerctld* has the ability to change an "active" player, which can be useful when you have multiple simultaneous media streams:

To switch to the next player, use:

```
$ playerctld shift
```

To switch to the previous player, use:

```
$ playerctld unshift
```

### mpris-player-control

The [mpris_player_control](https://gitlab.com/axdsop/nix-dotfiles/tree/master/Configs/polybar/scripts/mpris_player) is a shell script which integrates `dbus-send` and `pactl` to control MPRIS clients. It supports the Play, Pause, PlayPause and Stop actions and sink volume control (mute/unmute/up/down) for [Spotify](Spotify.md).

Run `mpris_player_control -h` to show basic script usage.

### D-Bus

An alternative to the above is to manually use [D-Bus](D-Bus.md), which should be available by default as it is a dependency of [systemd](Systemd.md).

For example, the following commands can be used to control [Spotify](Spotify.md) with the supported [Methods](https://specifications.freedesktop.org/mpris-spec/latest/Player_Interface.html#methods):

```
$ dbus-send --print-reply --dest=org.mpris.MediaPlayer2.spotify /org/mpris/MediaPlayer2 org.mpris.MediaPlayer2.Player.Method
```

Similarly using [busctl(1)](https://man.archlinux.org/man/busctl.1):

```
$ busctl --user call org.mpris.MediaPlayer2.spotify /org/mpris/MediaPlayer2 org.mpris.MediaPlayer2.Player Method
```

## Bluetooth

Media control from [Bluetooth headsets](Bluetooth_headset.md) and similar devices may be forwarded to MPRIS.

> **Note:** Some headphones such as Sony WH-1000XM3 provide an AVRCP interface. For these types *mpris-proxy* is not required. Just make sure you have [key bindings](Keyboard_shortcuts.md#customization) set up for media keys.

[Install](Help/Reading.md#installation-of-packages) the [bluez-utils](https://archlinux.org/packages/?name=bluez-utils) package and run `mpris-proxy`. In order to start up *mpris-proxy* in the background and/or when your system starts, [start/enable](Help/Reading.md#control-of-systemd-units) `mpris-proxy.service` with the `--user` flag.
