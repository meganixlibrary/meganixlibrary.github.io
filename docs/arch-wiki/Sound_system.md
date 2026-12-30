---
title: "Sound system"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Sound_system"
license: "GFDL-1.3-or-later"
categories: ["Sound"]
revision: 872171
updated: "2026-04-26"
---

# Sound system

**Related articles**

- [Codecs](Codecs_and_containers.md)
- [MIDI](MIDI.md)
- [PC speaker](PC_speaker.md)

Any [Linux](https://en.wikipedia.org/wiki/Linux) sound system consists of several layers:

- Drivers and low-level interfaces — hardware support and control.
- [User-mode](https://en.wikipedia.org/wiki/Protection_ring) API (libraries) — utilized and required by applications.
- User-mode sound servers **(optional)** — best for the complex desktop, needed for multiple simultaneous audio applications, and vital for more advanced capabilities, e.g. [pro audio](Professional_audio.md).
- Sound frameworks **(optional)** — higher-level application environments not involving server processes.

A default Arch Linux installation already includes the kernel sound system ([ALSA](Advanced_Linux_Sound_Architecture.md)), and lots of utilities for it can be installed from the [official repositories](https://wiki.archlinux.org/title/Official_repositories). If you want additional features you can install one of several [sound servers](Sound_system.md#sound-servers), [PipeWire](PipeWire.md) is the default choice in many distributions.

> **Tip:** For advanced topics, see [Professional audio](Professional_audio.md).

## Drivers and low-level interfaces

- **[Advanced Linux Sound Architecture](Advanced_Linux_Sound_Architecture.md) (ALSA)** — The default Linux kernel component providing device drivers and lowest-level support for audio hardware.
  <https://www.alsa-project.org/wiki/Main_Page> || present in stock kernel

- **[Open Sound System](Open_Sound_System.md) (OSS)** — The original sound system for Linux.
  <http://www.opensound.com/> || [oss](https://aur.archlinux.org/packages/oss/) (AUR)

## Sound servers

- **[JACK Audio Connection Kit](JACK_Audio_Connection_Kit.md)** — Sound server for pro audio use, especially for low-latency applications including recording, effects, realtime synthesis, and many others.
  <https://jackaudio.org/> || [jack](https://aur.archlinux.org/packages/jack/) (AUR), [jack2](https://archlinux.org/packages/?name=jack2)

- **Network Audio System** — An open-source, network-transparent, client–server audio transport system.
  <https://www.radscan.com/nas/nas-links.html> || [nas](https://aur.archlinux.org/packages/nas/) (AUR)

- **[PipeWire](PipeWire.md)** — Multimedia framework intended as a replacement for both PulseAudio and JACK, supports containers like [Flatpak](Flatpak.md).
  <https://pipewire.org/> || [pipewire](https://archlinux.org/packages/?name=pipewire)

- **[PulseAudio](PulseAudio.md)** — General purpose sound system intended for out-of-the-box audio, multiple simultaneous inputs, can handle complex setups; is network-capable.
  <https://www.freedesktop.org/wiki/Software/PulseAudio/> || [pulseaudio](https://archlinux.org/packages/?name=pulseaudio)

See also [Wikipedia:Sound server](https://en.wikipedia.org/wiki/Sound_server).
