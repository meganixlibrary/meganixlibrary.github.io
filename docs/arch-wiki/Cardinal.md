---
title: "Cardinal"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Cardinal"
license: "GFDL-1.3-or-later"
categories: ["Music"]
revision: 831825
updated: "2025-04-12"
---

# Cardinal

> **This article or section needs expansion.** **Reason:** Only basic installation info. Need verification from other users with different setups (e.g. more desktop environments, [PipeWire](PipeWire.md) vs [JACK Audio Connection Kit](JACK_Audio_Connection_Kit.md) vs pure [PulseAudio](PulseAudio.md) setups, not just [Xorg](Xorg.md), [i3](I3.md) and PipeWire). (Discuss in [Talk:Cardinal](https://wiki.archlinux.org/title/Talk:Cardinal))

[Cardinal](https://github.com/DISTRHO/Cardinal) is virtual modular synthesizer plugin, available as JACK standalone and AU, LV2, VST2 and VST3 audio plugin for FreeBSD, Linux, macOS and Windows.

It is based on the popular [VCV Rack](VCV_Rack.md) but with a focus on being a fully self-contained plugin version. It is [DPF](https://github.com/DISTRHO/DPF/)-based Rack wrapper that uses compiled-in modules and provides LV2/VST plugins plus a JACK app.

## Installation

Install [cardinal](https://archlinux.org/packages/?name=cardinal).

When using [PipeWire](PipeWire.md) install [pipewire-jack](https://archlinux.org/packages/?name=pipewire-jack).

> **This article or section needs expansion.** **Reason:** When not using pipewire, use JACK, write up basic how-to. (Discuss in [Talk:Cardinal](https://wiki.archlinux.org/title/Talk:Cardinal))

Otherwise start up [Jack](JACK_Audio_Connection_Kit.md).

## Usage

> **This article or section needs expansion.** **Reason:** There may be better way, perhaps explain difference between Rack (binary) and VCV Rack as whole vs Cardinal. Basic patch to test sound out? Or just tutorial or manual links? (Discuss in [Talk:Cardinal](https://wiki.archlinux.org/title/Talk:Cardinal))

Using [qpwgraph](https://archlinux.org/packages/?name=qpwgraph) connect Cardinal's audio_out_1 and 2 (for stereo) to your audio output.

Cardinal contains Rack, some third party modules (list [here](https://github.com/DISTRHO/Cardinal#included-modules)) and a few internal utilities all in a single binary.

Compared to [VCV Rack](VCV_Rack.md) Cardinal does not load external modules and does not connect to the official Rack library/store. All "Core" modules from Rack have been replaced by Cardinal equivalents, simplified to better work for an audio plugin. However the usage is very similar if not same. Left click and hold from jack to jack to make a connection using color from sequence, or right click to select specific color. For example you can follow [Omhri Cohen's RBYG color coding](https://soundand.design/cabling-conventions-in-vcv-rack-a-user-interface-note-a13e7453d957). Control and click lets you connect more cables from the same jack (in other words stacking them up). You can follow up using many tutorials online. For example Red Means Recording's [Intro to Eurorack (ft. VCV Rack) 2.5h long 4 part tutorial](https://www.youtube.com/watch?v=BTcP3DofZLY&list=PLcaEIjiwaCmTpG7i5Gm5jro0M6kXtl-zt).

## Troubleshooting

### Clicking Save As / Export does nothing

You are missing [xdg-desktop-portal](https://archlinux.org/packages/?name=xdg-desktop-portal) see [FAQ](https://github.com/DISTRHO/Cardinal/blob/main/docs/FAQ.md#on-bsdlinuxx11-the-menu-item-save-asexport-does-nothing)
