---
title: "PulseAudio/Examples: Mixing additional audio into the microphone's audio"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PulseAudio/Examples#Mixing_additional_audio_into_the_microphone's_audio"
license: "GFDL-1.3-or-later"
categories: ["Sound"]
revision: 858325
updated: "2025-12-21"
part_of: "PulseAudio/Examples.md"
---

# PulseAudio/Examples: Mixing additional audio into the microphone's audio

> **This article or section is out of date.** **Reason:** The `experimental_agc` and `extended_filter` args were [removed](https://gitlab.freedesktop.org/pulseaudio/pulseaudio/-/merge_requests/395) in PulseAudio 17.0, currently both pulse-autoconf and the manual configuration do not work. (Discuss in [Talk:PulseAudio/Examples](https://wiki.archlinux.org/title/Talk:PulseAudio/Examples))

Using a setup of null sinks and loopbacks you can mix arbitrary applications' audio output into your microphone's audio, for example to play sound effects or music on voice chat applications.

The setup suggested here will also play your sound effects back to you and use [PulseAudio echo cancellation](https://www.freedesktop.org/wiki/Software/PulseAudio/Documentation/User/Modules/#module-echo-cancel) to prevent the effects from feeding back into your microphone.

## PulseAudio management with pulse-autoconf

As of August 2020 there is [pulse-autoconf](https://aur.archlinux.org/packages/pulse-autoconf/) (AUR), a PulseAudio server dynamic configuration daemon that supports this setup with its 'EchoCancellationWithSourcesMix' preset and that comes with further benefits, such as dynamically reacting to changes in the PulseAudio server, for example when a headset or a webcam is plugged in or unplugged.

If [pulse-autoconf](https://aur.archlinux.org/packages/pulse-autoconf/) (AUR) does not work out for your use case, read on for the manual way.

## PulseAudio configuration

Symbology: `(Application)`, `{Audio source}`, `[Audio sink]`, `{m} = Monitor of audio sink`, `{}* = Fallback (default) source`, `[]* = Fallback (default) sink`

```
{Microphone}
    ||
{src_ec} -----------------> [sink_mix]{m}=={src_main}* -----> (Voice chat)
              Loopback            ^                                |
                                  | Loopback                       |
                                  |                                v
(Soundboard) ---------> [sink_fx]{m} -----------------------> [sink_main]*
                                             Loopback             ||
                                                              [Speakers]
```

- **{src_ec}, \[sink_main\]**: Echo cancellation "clones" of the microphone and speakers
- **\[sink_fx\]**: Virtual sink into which the sound effects are played
- **\[sink_mix\]**: Virtual sink where the microphone and the sound effects are mixed together
- **{src_main}**: Remap of "Monitor of sink_mix", to work around applications that do not allow recording from monitor sources

## Applications configuration

The applications providing the sound effects must

- Output to "sink_fx"

All other applications, including the voice chat, must

- Record audio from "src_main"
- Output to "sink_main"

Accordingly, these devices will be set as defaults. Controlling which application uses which audio source/sink can usually be done in the `pavucontrol` graphical PulseAudio control panel.

For some applications changing their sources or sinks in `pavucontrol` has no effect. In this case you can typically select the source or sink in the applications' audio settings.

**No application whatsoever** must record from, or output to, the "real" microphone or speakers, as this would bypass the echo cancellation.

Any echo cancellation or other audio processing provided by the voice chat application should be disabled – PulseAudio is doing this already, and as the application is not aware of the sound effects being played on the speakers, it will likely be ineffective in filtering them from the microphone anyway.

## Setup steps

1. Connect your microphone and headphones and make sure PulseAudio is configured correctly for their use, for example in the *Configuration* tab in `pavucontrol`
2. *First time only:*
   1. Save the template script below to an [executable](../../Help/Reading.md#make-executable) file of your choice
   2. Find the names of your microphone and headphones with `pactl list short sources | grep -v ".monitor"` and `pactl list short sinks`, respectively
   3. In the script, replace the values of `microphone` and `speakers` with the names of your microphone/headphones
3. Run the script
4. Run your voice chat application and make it record audio from "src_main" and output audio to "sink_main"
5. Run your sound effects application(s) and make them play to "sink_fx"

As for applications that can play sound effects, [castersoundboard-git](https://aur.archlinux.org/packages/castersoundboard-git/) (AUR) has been found to work quite well. It however needs to be closed and re-opened when PulseAudio is restarted.

## Teardown

The changes that the script makes to the running PulseAudio server are not permanent and will be lost when PulseAudio terminates.

To ditch the custom configuration, just restart PulseAudio, e.g. with `pactl exit`. (PulseAudio is socket-activated and will automatically start on demand.)

## Template script

```
#!/bin/sh

microphone="alsa_input.pci-0000_00_1b.0.analog-stereo"
speakers="alsa_output.pci-0000_00_1b.0.analog-stereo"

echo "Setting up echo cancellation"
pactl load-module module-echo-cancel use_master_format=1 aec_method=webrtc \
      aec_args="analog_gain_control=0\\ digital_gain_control=1\\ experimental_agc=1\\ noise_suppression=1\\ voice_detection=1\\ extended_filter=1" \
      source_master="$microphone" source_name=src_ec  source_properties=device.description=src_ec \
      sink_master="$speakers"     sink_name=sink_main sink_properties=device.description=sink_main

echo "Creating virtual output devices"
pactl load-module module-null-sink sink_name=sink_fx  sink_properties=device.description=sink_fx
pactl load-module module-null-sink sink_name=sink_mix sink_properties=device.description=sink_mix

echo "Creating remaps"
pactl load-module module-remap-source master=sink_mix.monitor \
      source_name=src_main source_properties="device.description=src_main"

echo "Setting default devices"
pactl set-default-source src_main
pactl set-default-sink   sink_main

echo "Creating loopbacks"
pactl load-module module-loopback latency_msec=60 adjust_time=6 source=src_ec          sink=sink_mix
pactl load-module module-loopback latency_msec=60 adjust_time=6 source=sink_fx.monitor sink=sink_mix
pactl load-module module-loopback latency_msec=60 adjust_time=6 source=sink_fx.monitor sink=sink_main
```

This script has been inspired by <https://askubuntu.com/a/915064> , for more in-depth information also see that post's author's [pulseaudio-config GitHub repository](https://github.com/toadjaune/pulseaudio-config).

Using `module-remap-source` to work around applications that do not accept a monitor as source is taken from <https://unix.stackexchange.com/a/608482> .
