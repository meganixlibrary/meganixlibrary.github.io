---
title: "Audacity"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Audacity"
license: "GFDL-1.3-or-later"
categories: ["Audio"]
revision: 887488
updated: "2026-10-11"
---

# Audacity

> **This article or section is a candidate for merging with [List of applications/Multimedia#Audio editors](List_of_applications/Multimedia/audio/audio-editors.md).** **Notes:** No content outside of a fixed issue and generic troubleshooting non-specific to it. (Discuss in [Talk:Audacity](https://wiki.archlinux.org/title/Talk:Audacity))

From [Audacity](https://www.audacityteam.org/):

Audacity is an easy-to-use, multi-track audio editor and recorder for Windows, macOS, GNU/Linux and other operating systems.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [audacity](https://archlinux.org/packages/?name=audacity) or [tenacity](https://archlinux.org/packages/?name=tenacity) package for the community fork created after the project was acquired by Muse Group.

## Troubleshooting

### High memory usage on Wayland

When recording or playing audio in Audacity under Wayland, memory usage is drastically growing while the Audacity window is in focus. This can cause the entire system to freeze and fail the recording. Until this memory leak is fixed, it is recommended to start Audacity with

```
$ GDK_BACKEND=x11 audacity
```

See [FS#77335](https://bugs.archlinux.org/task/77335) for more context.

[This issue appears to have been fixed as of February 2024](https://github.com/audacity/audacity/pull/5977#event-11889825129), with Audacity pushing

```
$ Exec=env GDK_BACKEND=x11 UBUNTU_MENUPROXY=0 audacity %F
```

to the audacity.desktop file.

### Cannot record from microphone under PulseAudio

Refer to [PulseAudio/Troubleshooting#Audacity](PulseAudio/Troubleshooting.md#audacity)
