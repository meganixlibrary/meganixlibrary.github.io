---
title: "Steam/Game-specific troubleshooting: Games: Prison Architect"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Prison_Architect"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Prison Architect

## ALSA error when using PulseAudio or PipeWire

The error:

```
ALSA lib pcm_dmix.c:1018:(snd_pcm_dmix_open) unable to open slave
```

was resolved by installing:

- [pulseaudio-alsa](https://archlinux.org/packages/?name=pulseaudio-alsa)
- [lib32-libpulse](https://archlinux.org/packages/?name=lib32-libpulse)
- [pipewire-alsa](https://archlinux.org/packages/?name=pipewire-alsa)

per [PulseAudio#ALSA](../../../PulseAudio/back-end-configuration.md#alsa).

Alternatively, if running the game through Steam, you can force the game to be ran through proton, and that can resolve other audio errors.

You can do this by opening the game's properties through steam, and under "general" tick the "Force the use of a specific Steam Play comparability tool", and then select a proton version from the dropdown below

## Game only starting in safe mode

If the game does not start, but Steam thinks it is running, probably the Paradox launcher has problems running properly. If this is the case, you will find some processes running in background:

`$ ps -ef | grep paradoxlauncher`

Kill them all, then modify the game startup options as follows:

```
LD_PRELOAD=/usr/lib64/libc.so %command%
```

Eventually, if the above option has not worked, an option to skip it:

```
./PrisonArchitect %command%
```

Note: even if we are using another executable to start the game, `%command%` has to be added at the end of the command to trick Steam.
