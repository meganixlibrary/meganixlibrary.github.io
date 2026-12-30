---
title: "PulseAudio/Examples: Capturing sound of only the specified applications"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PulseAudio/Examples#Capturing_sound_of_only_the_specified_applications"
license: "GFDL-1.3-or-later"
categories: ["Sound"]
revision: 858325
updated: "2025-12-21"
part_of: "PulseAudio/Examples.md"
---

# PulseAudio/Examples: Capturing sound of only the specified applications

> **Note:**
> - [pw-cat(1)](https://man.archlinux.org/man/pw-cat.1) supports this natively via `--target` without any setup needed. If you have a [PipeWire](../../PipeWire.md) setup, you may want to look into this instead.
> - Use `pactl list sink-inputs` to determine the application name for `sink-input-by-application-name`.
> - You can redirect multiple applications into the null sink if you wish to capture more than one.

For multiple reasons, you may only want to capture audio from a single application. Maybe because you are trying to capture a game and do not want the voice call chatter to be included. This involves creating a null sink, redirecting the existing audio output of the application to this null sink and loading the loopback module so you can still hear the sound emitted by the application. You can create a short script as a hook for the recording software of your choice:

```
if ! pactl list short sources | grep gameaudio.monitor >/dev/null; then
	previous_default_sink=$(pactl get-default-sink)
	pactl load-module module-null-sink sink_name=gameaudio
	SINK_MOVE=$(pactl list sink-inputs | grep -Eo "(Sink Input #[0-9]+|sink-input-by-application-name:Application_name)" | grep -A1 "Application_name" | grep "Sink Input" | cut -d " " -f3 | tr -d "#")
	pactl move-sink-input $SINK_MOVE gameaudio
	pactl load-module module-loopback latency_msec=1 source=gameaudio.monitor sink=$previous_default_sink
	pactl set-default-sink $previous_default_sink
fi
```

It is necessary to restore the default sink, as PulseAudio may see only a single sink is in-use and redirect all future audio streams to the null sink, leading to unwanted audio to be included.

You can then use the new sink in the recording software of your choice. E.g with raw [ffmpeg](https://archlinux.org/packages/?name=ffmpeg):

```
$ SOURCE=$(pactl list short sources | grep gameaudio.monitor | cut -d "	" -f1)
$ ffmpeg -f pulse -ac 2 -i $SOURCE file.ogg
```
