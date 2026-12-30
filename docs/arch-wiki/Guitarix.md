---
title: "Guitarix"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Guitarix"
license: "GFDL-1.3-or-later"
categories: ["Music"]
revision: 872320
updated: "2026-04-27"
---

# Guitarix

**Related articles**

- [Professional audio](Professional_audio.md)
- [Sound system](Sound_system.md)
- [JACK](JACK_Audio_Connection_Kit.md)
- [Realtime kernel](Realtime_kernel.md)
- [envy24control](Envy24control.md)

[Guitarix](https://guitarix.org/) is a free and open source software virtual guitar amplifier for Linux. Though originally created to be used with the [JACK Audio Connection Kit](JACK_Audio_Connection_Kit.md), it is compatible with [PipeWire](PipeWire.md).

Guitarix takes the signal from a guitar like a real amp, as a mono-signal from a sound card. The input is processed by a main amp and a rack-section. Both can be routed separately and deliver a processed stereo-signal via native JACK or via the new low-level multimedia framework PipeWire. The signal is processed with minimum latency, taking less than 10ms to be processed.

It includes a rack, that can be filled with effects from more than 25 built-in modules including, from a simple noise gate to brain-slashing modulation f/x like flanger, phaser or auto-wah.

## Hardware requirements

In order to use Guitarix, users need to connect the guitar cable into an audio interface. The audio interface converts the audio signal coming from the guitar pickups into a digital signal, then, through an USB-A or USB-C, depending on the interface model, it sends it into the computer. An audio server then is used to send the signal into Guitarix, to allow the use of effects.

> **Note:** Some guitar multi-effect processors like the [BOSS GT-1](https://www.boss.info/global/products/gt-1/) or [GT-1000](https://www.boss.info/global/products/gt-1000/) can act as audio interface, allowing users to mix the built-in effects with Guitarix.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [guitarix](https://archlinux.org/packages/?name=guitarix) package. For a set of extra lv2 plugins for Guitarix, install [gxplugins.lv2](https://archlinux.org/packages/?name=gxplugins.lv2). The [guitarix.vst-git](https://aur.archlinux.org/packages/guitarix.vst-git/) (AUR) package provides extra VST3 plugins to be used with Guitarix.

### Audio server configuration

Since Guitarix interacts with [JACK](JACK_Audio_Connection_Kit.md) to provide real-time, low-latency audio, users can either use native JACK, or use PipeWire.

#### JACK-only

To use it with JACK, install [JACK](JACK_Audio_Connection_Kit.md) and follow the [Professional audio#JACK-only](Professional_audio.md#jack-only) section.

#### PipeWire-only

Install [PipeWire](PipeWire.md) and follow the [Professional audio#PipeWire-only](Professional_audio.md#pipewire-only) section.

PipeWire provides JACK compatibility through [pipewire-jack](https://archlinux.org/packages/?name=pipewire-jack), which can be used with [qpwgraph](https://archlinux.org/packages/?name=qpwgraph) to create the correct audio routing, manage virtual wiring and sinks. for Guitarix, it will allow to route the audio coming from an audio interface into Guitarix, then to the system speakers.

## System configuration

Before start using Guitarix, users should follow [Professional audio#Optimizing system configuration](Professional_audio.md#optimizing-system-configuration) and apply the required system optimizations. The following section resumes it as follows:

### Groups

In order to ensure a low latency for the current user, the user must be a member of the `realtime` and `audio` groups. [Install](Help/Reading.md#installation-of-packages) the [realtime-privileges](https://archlinux.org/packages/?name=realtime-privileges) package, then [add your user](Users_and_groups.md#group-management) to these groups.

## Latency

To reduce the audio latency, copy PipeWire configuration files from `/usr/share/pipewire/` to the user location `~/.config/pipewire/` and edit `jack.conf`:

`~/.config/pipewire/jack.conf`
```
# global properties for all jack clients

jack.properties = {
    node.latency       = 128/48000
}
```

> **Tip:** In case you wish to use a sample rate of 192Khz, set the sample rate value to 2048/192000. PipeWire allows to dynamically switch sample rates. See [PipeWire#Changing the default sample rate](PipeWire.md) and [PipeWire#JACK clients](PipeWire.md#jack-clients) for more detailed information.

## Ulimit

By default, ulimit value is not set to `unlimited`. Therefore, users may find themselves with:

```
init *** mlockall failed
```

This can be fixed by creating an exception rule.

Create/edit the file `/etc/security/limits.d/audio.conf`, and add:

```
@audio   -  rtprio     95
@audio   -  memlock    unlimited
```

[Add your user](Users_and_groups.md#group-management) to the `audio` group and reboot to apply the changes.

## QPWGraph

[QPWGraph](https://gitlab.freedesktop.org/rncbc/qpwgraph) is a Qt-based Graph/Patchbay for PipeWire, inspired by the JACK tool QjackCtl. It allows to save and manage and route wire sets. For Guitarix, it helps with routing the audio signals from the audio interface.

### Installation

[Install](Help/Reading.md#installation-of-packages) the [qpwgraph](https://archlinux.org/packages/?name=qpwgraph) package.

### Configuration with Guitarix

Run QPWGraph and Guitarix. then, pipe the output of your audio interface to the input of Guitarix and the output of Guitarix to the input of your speakers by dragging the virtual wiring. Once done, you should now be able to play your guitar and hear the audio being routed from Guitarix to your speakers.

> **Tip:** Guitarix can be combined with a DAW such as [Reaper](https://www.reaper.fm/), for professional music production. See [List of applications/Multimedia#Digital audio workstations](List_of_applications/Multimedia/audio/digital-audio-workstations.md) for more alternatives.

## Troubleshooting

> **This article or section needs expansion.** **Reason:** The troubleshooting section needs to be added and expanded (Discuss in [Talk:Guitarix](https://wiki.archlinux.org/title/Talk:Guitarix))

## See also

- [Official website](https://guitarix.org/)
- [Subreddit for Guitarix](https://www.reddit.com/r/Guitarix/)
- [PipeWire Wiki on Freedesktop GitLab](https://gitlab.freedesktop.org/pipewire/pipewire/-/wikis/home)
- [Official bug tracker for Guitarix](https://sourceforge.net/p/guitarix/bugs)
- [Official documentation](https://sourceforge.net/p/guitarix/wiki/Main_Page/)
- [Information on setting the sample rates dynamically for PipeWire](https://bbs.archlinux.org/viewtopic.php?id=290859)
- [Setting up HI-Fi for PipeWire](https://forum.endeavouros.com/t/hifi-sound-configuration-for-pipewire/65407)
