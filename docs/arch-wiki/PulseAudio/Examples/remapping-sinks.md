---
title: "PulseAudio/Examples: Remapping sinks"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PulseAudio/Examples#Remapping_sinks"
license: "GFDL-1.3-or-later"
categories: ["Sound"]
revision: 858325
updated: "2025-12-21"
part_of: "PulseAudio/Examples.md"
---

# PulseAudio/Examples: Remapping sinks

The [module-remap-sink](https://www.freedesktop.org/wiki/Software/PulseAudio/Documentation/User/Modules/#module-remap-sink) module creates a virtual sink, which is identified as a unique sink, but is connected to the master sink by a virtual stream. In doing so, it has the ability to remap how the master sink's channels are used for playback.

## Remapping select audio sources

Naturally, the virtual sink has its own monitor, which can be used as a source only capturing applications using the virtual sink. *sink_name* can be determined by looking at the `name` field in `pacmd list-sinks`. As with other modules, it can be invoked from `/etc/pulse/default.pa`, or using `pacmd`:

```
$ pacmd load-module module-remap-sink sink_name=secondary master=sink_name
```

For instance, to record a program's output without including any other system sounds, you could:

- Load the module by running the command.
- Using *pavucontrol*, in the *Playback* tab, change the desired program's output device to the remapping. Repeat for any other programs whose audio should be included.
- Activate the recording program.
- In *pavucontrol*, in the *Recording* tab, change the recording program's input to the *Monitor of* option for the remapping.

## Remap stereo to mono

Remap a stereo input-sink to a mono sink by creating a virtual sink. It would be useful if you only have one speaker. Add to `/etc/pulse/default.pa`:

```
load-module module-remap-sink master=alsa_output.pci-0000_00_1f.5.analog-stereo sink_name=mono sink_properties="device.description='Mono'" channels=2 channel_map=mono,mono
# Optional: Select new remap as default
set-default-sink mono
```

(replace `alsa_output.pci-0000_00_1f.5.analog-stereo` in the sound card name shown from `pacmd list-sinks`)

Switch player between virtual mono sink and real stereo sink.

## Remap left or right to mono

Particularly useful in the case an audio stream has different content in the left and right channels, such as Japanese television broadcasts with bilingual audio.

```
# For Japanese bilingual TV
load-module module-remap-sink sink_name=Left-to-Mono sink_properties="device.description='Left to Mono (5.1 AC3 on ALC892 Digital)'" master=alsa_output.pci-0000_00_1b.0.iec958-ac3-surround-51 channels=2 master_channel_map=mono,mono channel_map=front-left,rear-left
load-module module-remap-sink sink_name=Right-to-Mono sink_properties="device.description='Right to Mono (5.1 AC3 on ALC892 Digital)'" master=alsa_output.pci-0000_00_1b.0.iec958-ac3-surround-51 channels=2 master_channel_map=mono,mono channel_map=front-right,rear-right
```

Replace `alsa_output.pci-0000_00_1b.0.iec958-ac3-surround-51` (5.1 AC3 on ALC892 Digital) with your own card (`pacmd list-sinks`).

> **Note:**
> - *master_channel_map* is a list of outputs to be remapped to.
> - *channel_map* is a list of inputs to be remapped from.
> - A stereo card will not have to specify as many channels, eg. `channels=1 master_channel_map=mono channel_map=right`

## Remap for broadcasting software

If you do not want to capture sound from the application you need to create Remap sink:

```
### Create Remap sink
load-module module-remap-sink sink_name=Remap_sink master=SINK_NAME channels=2 remix=no
set-default-sink Remap_sink
```

> **Note:** Replace `SINK_NAME` with the real name of the master sink `pacmd list-sinks`.

Then restart PulseAudio daemon:

```
$ pulseaudio -k
$ pulseaudio --start
```

Now you need set the `Remap_sink` as the default sound source in broadcast software

> **Note:** Use environment variable `PULSE_SINK=SINK_NAME` for applications, sound that does not need to be captured.

## Remap left (or right) input to mono for stereo use

Sometimes the incoming audio is only present on one channel (e.g. when using a mono XLR microphone on a two channel audio interface that is configured as stereo input by default). Using `module-remap-source`, the left channel can be remapped to be a mono source for further use:

```
load-module module-remap-source master=alsa_input.usb-BEHRINGER_UMC204HD_192k-00.analog-stereo channels=1 master_channel_map=front-left channel_map=mono
```

> **Note:**
> - Replace `alsa_input.usb-BEHRINGER_UMC204HD_192k-00.analog-stereo` with the real name of the source `pacmd list-sources`.
> - Replace `master_channel_map` variable `front-left` with the channel to take as a mono source.
