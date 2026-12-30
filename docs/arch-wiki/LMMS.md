---
title: "LMMS"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/LMMS"
license: "GFDL-1.3-or-later"
categories: ["Music"]
revision: 826711
updated: "2025-02-09"
---

# LMMS

[LMMS](https://lmms.io/) is a free cross-platform software which allows you to produce music with your computer. This covers creating melodies and beats, synthesizing and mixing sounds and arranging samples. You can have fun with your MIDI keyboard and much more – all in a user-friendly and modern interface. Furthermore LMMS comes with many ready-to-use instrument and effect plugins, presets and samples.

## Installation

[Install](Help/Reading.md#installation-of-packages) [lmms](https://archlinux.org/packages/?name=lmms), or [lmms-git](https://aur.archlinux.org/packages/lmms-git/) (AUR) for the development version. See [\[1\]](https://github.com/LMMS/lmms/releases) for release notes.

As always, if you want to use multiple audio applications simultaneously but your hardware does not natively support this, you will need either a [usermode sound server](Sound_system.md#sound-servers), or to configure [ALSA dmix](Advanced_Linux_Sound_Architecture.md#software-mixing).

## MIDI and soundfonts

Depending on your setup and the installation method, you might need to manually setup a [soundfont](MIDI.md#list-of-soundfonts) and [Timidity](Timidity++.md).

Then, you will need to edit the FluidSynth configuration file: `/etc/conf.d/fluidsynth`. For the audio driver, choose the sound server that you installed.

[Start](Help/Reading.md#control-of-systemd-units) the [user service](Systemd/User.md) `fluidsynth.service`.

When LMMS starts, it will prompt you with the settings. Go to the audio settings, choose the same interface that you set for FluidSynth, and restart LMMS if you made a switch.

## Troubleshooting

Some users are having troubles with drag-and-drop support on Wayland. To restore this functionality, you can try setting the environment variable `QT_QPA_PLATFORM=xcb` to let LMMS start in [Xwayland](Wayland.md#xwayland).
