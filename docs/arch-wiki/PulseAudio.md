---
title: "PulseAudio"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PulseAudio"
license: "GFDL-1.3-or-later"
categories: ["Sound"]
revision: 861028
updated: "2026-01-13"
---

# PulseAudio

**Related articles**

- [/Examples](PulseAudio/Examples.md)
- [/Troubleshooting](PulseAudio/Troubleshooting.md)
- [PipeWire](PipeWire.md)

[PulseAudio](https://en.wikipedia.org/wiki/PulseAudio) is a general purpose sound server intended to run as a middleware between your applications and your hardware devices, either using [Advanced Linux Sound Architecture](Advanced_Linux_Sound_Architecture.md) (ALSA) or [Open Sound System](Open_Sound_System.md) (OSS). It also offers easy network streaming across local devices using [Avahi](Avahi.md) if enabled. While its main purpose is to ease audio configuration, its modular design allows more advanced users to configure the daemon precisely to best suit their needs.

> **Note:** Some confusion may occur between ALSA and PulseAudio. ALSA includes a Linux kernel component with sound card drivers, as well as a userspace component, `libasound`.[\[1\]](https://www.alsa-project.org/main/index.php/Download) PulseAudio builds only on the kernel component, but offers compatibility with `libasound` through [pulseaudio-alsa](https://archlinux.org/packages/?name=pulseaudio-alsa).[\[2\]](https://www.freedesktop.org/wiki/Software/PulseAudio/FAQ/#canigetossandalsaapplicationstoworkwithpulseaudio)

## Parts of this page

- [Installation](PulseAudio/installation.md)
- [Configuration](PulseAudio/configuration.md)
- [Running](PulseAudio/running.md)
- [Stopping](PulseAudio/stopping.md)
- [Back-end configuration](PulseAudio/back-end-configuration.md)
- [Audio post-processing](PulseAudio/audio-post-processing.md)
- [Applications](PulseAudio/applications.md)
- [Networked audio](PulseAudio/networked-audio.md)
- [Tips and tricks](PulseAudio/tips-and-tricks.md)
- [Advanced configuration and use cases](PulseAudio/advanced-configuration-and-use-cases.md)
- [Troubleshooting](PulseAudio/troubleshooting-2.md)
- [See also](PulseAudio/see-also.md)
