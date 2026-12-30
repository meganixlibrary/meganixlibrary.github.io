---
title: "Professional audio/Examples"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Professional_audio/Examples"
license: "GFDL-1.3-or-later"
categories: ["Sound"]
revision: 849884
updated: "2025-10-20"
---

# Professional audio/Examples

**Related articles**

- [Professional audio](../Professional_audio.md)
- [Professional audio/Development](Development.md)

> **This article or section is a candidate for merging with [Professional audio](../Professional_audio.md).** **Notes:** **(a)** This article is extremely small—no reason to make it separate instead of some sort of (sub)sections. **(b)** Both [PulseAudio](../PulseAudio.md) and [JACK Audio Connection Kit](../JACK_Audio_Connection_Kit.md) are replaced by [PipeWire](../PipeWire.md). What about just removing the article? or replacing it with a small notion?.. (Discuss in [Talk:Professional audio/Examples](https://wiki.archlinux.org/title/Talk:Professional_audio/Examples))

This article is dedicated for advanced setups of a [professional audio](../Professional_audio.md) (pro audio) environment like combinations of [sound servers](../Sound_system.md#sound-servers) or a complex startup procedure to account for special use cases and hybrid systems (e.g pro audio and virtualization host on one machine).

## Advanced sound server setups

Some [multimedia](../List_of_applications/Multimedia.md) applications and especially [web browsers](../List_of_applications/Internet/web-browsers.md) and [games](../List_of_games.md) do not provide a JACK client and thus, either depend on other sound server packages or just do not make a sound when JACK is running. Although you might want a streamlined pro audio system, you cannot do without some of the aforementioned applications. For that reason you would want to run a combination of sound servers and (automatically) route them into one another.

This layout illustrates a layer model some advanced sound server setups to be discussed:

```
     #PulseAudio+JACK

┌───────────────────────┐
│      Applications     │
├──────────────┬────────┤
│  PulseAudio  │  JACK  │
├──────────────┴────────┤
│         ALSA          │
└───────────────────────┘
```

### PulseAudio+JACK

[PulseAudio](../PulseAudio.md) has become a popular sound server as it is easier to use and widely adopted by most desktop applications in contrast to JACK. Thus, you usually need to [install](../PulseAudio/installation.md) it on a desktop system. On the other hand PulseAudio can be cumbersome, if you want to use [JACK on demand](../JACK_Audio_Connection_Kit.md#pulseaudio) for pro audio work on a hybrid system.

To maintain desktop audio capabilities a configuration for routing [PulseAudio through JACK](../PulseAudio/Examples/pulseaudio-through-jack.md) is employed. Most preferably use [the KXStudio method](../PulseAudio/Examples/pulseaudio-through-jack.md#the-kxstudio-method) by installing [pulseaudio-jack](https://archlinux.org/packages/?name=pulseaudio-jack) and [jack2-dbus](https://archlinux.org/packages/?name=jack2-dbus) for running [Jack2](../JACK_Audio_Connection_Kit.md#jack2). Graphical management of the bridge between PulseAudio and JACK can be done via [cadence](https://aur.archlinux.org/packages/cadence/) (AUR).

If you're using [qjackctl](https://archlinux.org/packages/?name=qjackctl) instead, the default sink and source has to be set after JACK startup using the following script:

```
#!/bin/bash
pacmd set-default-sink jack_out
pacmd set-default-source jack_in
exit 0
```

More information on how to use that script can be found in [PulseAudio/Examples#The shell script method](../PulseAudio/Examples/pulseaudio-through-jack.md#the-shell-script-method).
