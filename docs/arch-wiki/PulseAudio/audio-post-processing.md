---
title: "PulseAudio: Audio post-processing"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PulseAudio#Audio_post-processing"
license: "GFDL-1.3-or-later"
categories: ["Sound"]
revision: 861028
updated: "2026-01-13"
part_of: "PulseAudio.md"
---

# PulseAudio: Audio post-processing

## PulseEffects

[PulseEffects](https://github.com/wwmm/easyeffects/tree/pulseaudio-legacy) is a GTK advanced utility for applying several audio effects (e.g. Noise reduction, Equalizer etc.) to audio input and output.

> **Note:** PulseEffects new version ([EasyEffects](../PipeWire.md#easyeffects)) only supports [PipeWire](../PipeWire.md). You need to install the legacy version ([pulseeffects-legacy](https://aur.archlinux.org/packages/pulseeffects-legacy/) (AUR) or [pulseeffects-legacy-git](https://aur.archlinux.org/packages/pulseeffects-legacy-git/) (AUR)) to use it with PulseAudio.

You may need to also install its optional dependency [lsp-plugins](https://archlinux.org/packages/?name=lsp-plugins) in order to get plugins to work. If PulseEffects plugins are greyed out after installing plugins, trying to start the daemon produces an error, or no devices are shown in the *Settings > PulseAudio* tab, consider clearing the cache as shown in [\[4\]](https://github.com/wwmm/easyeffects/issues/488#issuecomment-484101349).

A collection of PulseEffects presets can be found in [community presets](https://github.com/wwmm/easyeffects/wiki/Community-presets).

## Equalization

If you want to use a different equalizer rather that the one integrated in [#PulseEffects](audio-post-processing.md#pulseeffects), there are the following options.

### LADSPA module

Install [pulseaudio-equalizer-ladspa](https://archlinux.org/packages/?name=pulseaudio-equalizer-ladspa), an equalizer based on LADSPA [swh-plugins](https://archlinux.org/packages/?name=swh-plugins). Launch `pulseaudio-equalizer-gtk` GUI and tweak the parameters to match your expectations.

### Integrated module

PulseAudio has an integrated 10-band equalizer system. In order to use it, install [pulseaudio-equalizer](https://archlinux.org/packages/?name=pulseaudio-equalizer) and load `module-equalizer-sink`:

> **Warning:** PulseAudio equalizer module is considered [unstable and might be removed from PulseAudio](https://lists.freedesktop.org/archives/pulseaudio-discuss/2014-March/020174.html).

```
$ pactl load-module module-equalizer-sink
```

Also load `module-dbus-protocol` if your configuration does not load it by default.

To start the GUI, run `qpaeq`.

> **Note:** If *qpaeq* has no effect, install [pavucontrol](https://archlinux.org/packages/?name=pavucontrol) and change "ALSA Playback on" to "FFT based equalizer on ..." while the media player is running.

To load the equalizer module on every boot, create a *.pa* file in `/etc/pulse/default.pa.d/` or edit `~/.config/pulse/default.pa` and add the following lines:

```
### Load the integrated PulseAudio equalizer
load-module module-equalizer-sink
```

> **Note:** The equalizer sink needs to be loaded after the master sink is already available.

## Dynamic Range Compression

[Dynamic range compression](https://en.wikipedia.org/wiki/Dynamic_range_compression) can be done with [#PulseEffects](audio-post-processing.md#pulseeffects), however PulseEffects might introduce much overhead and latency to audio stream, so if you only need a compression effect and a minor load on the system, other options are available using a [module-ladspa-sink](https://www.freedesktop.org/wiki/Software/PulseAudio/Documentation/User/Modules/#module-ladspa-sink).

### Steve Harris plugin

Steve Harris LADSPA is a set of plugins containing various compression modules. Install [swh-plugins](https://archlinux.org/packages/?name=swh-plugins) and edit the configuration as the following:

`~/.config/pulse/default.pa`
```
.include /etc/pulse/default.pa

set-default-sink your_card_sink_name

load-module module-ladspa-sink sink_name=shw_sc4 sink_master=your_card_sink_name plugin=sc4_1882 label=sc4 control=,,,,,,
set-default-sink shw_sc4
```

You have to specify your card sink name, get it from `pacmd list-sinks`. In order to apply the changes, stop and restart PulseAudio. The above configuration has empty control options using the default values.

To tweak the module with custom control parameters, fill them respecting the right order.

| Control option | Description |
|---|---|
| RMS/peak (0/1) | The blanace between the RMS and peak envelope followers. RMS is generally better for subtle, musical compression and peak is better for heavier, fast compression and percussion. |
| Attack time (ms) | The attack time in milliseconds. |
| Release time (ms) | The release time in milliseconds. |
| Threshold level (dB) | The point at which the compressor will start to kick in. |
| Ratio (1:n) | The gain reduction ratio used when the signal level exceeds the threshold. 1 means no compression; higher values stronger compression. |
| Knee radius (dB) | The distance from the threshold where the knee curve starts. |
| Makeup gain (dB) | Controls the gain of the makeup input signal in decibels. |

Other plugins can be found in [Steve Harris' LADSPA Plugin Documentation](http://plugin.org.uk/ladspa-swh/docs/ladspa-swh.html).

### Calf plugin

For a more professional compressor, you can use the one developed by [Calf Studio Gear](https://calf-studio-gear.org/) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2025-08-16—SSL error\]. Install [calf-ladspa](https://aur.archlinux.org/packages/calf-ladspa/) (AUR) and edit the configuration as the following

`~/.config/pulse/default.pa`
```
.include /etc/pulse/default.pa

set-default-sink your_card_sink_name

load-module module-ladspa-sink sink_name=calf_comp_x2 sink_master=your_card_sink_name plugin=veal label=Compressor control=,,,,,,,,,,
set-default-sink calf_comp_x2
```

The plugin has 11 control options. If you want to insert custom values, read the following table and do not forget to specify them in the right order.

| Control option | Default | Min | Max | Type | Info |
|---|---|---|---|---|---|
| Bypass | 0 | 0 | 1 | Bool |  |
| Level in | 1 | 0.015625 | 64 | Float db |  |
| Threshold | 0.125 | 0.000976563 | 1 | Float dbFs | For example, to set -18 db, the right value is 10^(-18/20) = 0.158 |
| Ratio | 2 | 1 | 20 | Float |  |
| Attack | 20 | 0.01 | 2000 | Float ms |  |
| Release | 250 | 0.01 | 2000 | Float ms |  |
| Makeup | 1 | 1 | 64 | Float db |  |
| Knee | 2.828427125 | 1 | 8 | Float db |  |
| RMS/Peak | 0 | 0 | 1 | Bool | 0 = RMS; 1 = Peak |
| Stereo Link | 0 | 0 | 1 | Bool | 0 = Average; 1 = Max |
| Mix | 1 | 0 | 1 | Float | Percentage |
| To understand the meaning of every single option, read the [Calf Compressor Documentation](https://calf-studio-gear.org/doc/Compressor.html) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2025-08-16—SSL error\]. |  |  |  |  |  |

## Microphone echo/noise cancellation

Arch does not load the PulseAudio echo-cancellation module by default, therefore, we have to add it in `/etc/pulse/default.pa.d/`. First you can test if the module is present with `pacmd` and entering `list-modules`. If you cannot find a line showing `name: <module-echo-cancel>` you have to create:

`/etc/pulse/default.pa.d/noise-cancellation.pa`
```
### Enable Echo/Noise-Cancellation
load-module module-echo-cancel use_master_format=1 aec_method=webrtc aec_args="analog_gain_control=0 digital_gain_control=1" source_name=echoCancel_source sink_name=echoCancel_sink
set-default-source echoCancel_source
set-default-sink echoCancel_sink
```

then restart PulseAudio:

```
$ pulseaudio -k
$ pulseaudio --start
```

and check if the module is activated by starting *pavucontrol*. Under *Recording*, the input device should show *Echo-Cancel Source Stream from*.

Turning on `beamforming=1` in the `aec_args` can also significantly reduce background noise if you have more than one microphone (which is common on many new laptops). However, beamforming requires specifying your `mic_geometry` (see below).

If you want existing streams to be automatically moved to the new sink and source, you have to load the [module-switch-on-connect](../Bluetooth_headset.md#setting-up-auto-connection) with `ignore_virtual=no` before.

> **Note:** If you plug in a USB sound card or headset, or you have for example a 5.1 Speaker configuration and plug in a headset on your front audio connectors after you have loaded the `module-echo-cancel`, you have to manually unload and load the `module-echo-cancel` again, because unfortunately there is no way to tell the module that it should automatically switch to the new default 'source_master' and 'source_sink'. See [\[5\]](https://gitlab.freedesktop.org/pulseaudio/pulseaudio/issues/196).

### Possible 'aec_args' for 'aec_method=webrtc'

> **This article or section is out of date.** **Reason:** Some args were [removed](https://gitlab.freedesktop.org/pulseaudio/pulseaudio/-/merge_requests/395) in PulseAudio 17.0. (Discuss in [Talk:PulseAudio](https://wiki.archlinux.org/title/Talk:PulseAudio))

Here is a list of possible 'aec_args' for 'aec_method=webrtc' with their default values [\[6\]](https://github.com/pulseaudio/pulseaudio/blob/master/src/modules/echo-cancel/webrtc.cc)[\[7\]](https://www.freedesktop.org/wiki/Software/PulseAudio/Documentation/User/Modules/#aec_args):

- `analog_gain_control=1` - Analog AGC - 'Automatic Gain Control' done over changing the volume directly - Will most likely lead to [distortions](Troubleshooting.md#microphone-distorted-due-to-automatic-adjustment).
- `digital_gain_control=0` - Digital AGC - 'Automatic Gain Control' done in post processing (higher CPU load).
- `experimental_agc=0` - Allow enabling of the webrtc experimental AGC mechanism.
- `agc_start_volume=85` - Initial volume when using AGC - Possible values 0-255 - A too low initial volume may prevent the AGC algorithm from ever raising the volume high enough [\[8\]](https://www.freedesktop.org/wiki/Software/PulseAudio/Notes/9.0/).
- `high_pass_filter=1` - ?
- `noise_suppression=1` - Noise suppression.
- `voice_detection=1` - VAD - Voice activity detection.
- `extended_filter=0` - The extended filter is more complex and less sensitive to incorrect delay reporting from the hardware than the regular filter. The extended filter mode is disabled by default, because it seemed produce worse results during double-talk [\[9\]](https://www.freedesktop.org/wiki/Software/PulseAudio/Notes/9.0/). Enable this option if your microphone or speaker has a larger latency, for example, if you use a wireless microphone or some HDMI TVs as speaker.
- `intelligibility_enhancer=0` - Some bits for webrtc intelligibility enhancer.
- `drift_compensation=0` - Drift compensation to allow echo cancellation between different devices (such as speakers on your laptop and the microphone on your USB webcam). - only possible with "mobile=0".
- `beamforming=0` - This can significantly reduce background noise. See [\[10\]](https://www.freedesktop.org/wiki/Software/PulseAudio/Documentation/User/Modules/#aec_args)[\[11\]](https://arunraghavan.net/2016/06/beamforming-in-pulseaudio/)
  - `mic_geometry=x1,y1,z1,x2,y2,z2` - Only with "beamforming=1".
  - `target_direction=a,e,r` - Only with "beamforming=1". Note: If the module does not want to load with this argument, set azimuth (a) to the desired value, but set elevation (e) and radius (r) to 0.
- `mobile=0` - ?
  - `routing_mode=speakerphone` - Possible Values "quiet-earpiece-or-headset,earpiece,loud-earpiece,speakerphone,loud-speakerphone" - only valid with "mobile=1".
  - `comfort_noise=1` - ? - only valid with "mobile=1".

### Disable audio post processing in certain applications

If you are using the [module-echo-cancel](audio-post-processing.md#microphone-echonoise-cancellation), you probably do not want other applications to do additional audio post processing. Here is a list for disabling audio post processing in following applications:

- Mumble:
  1. *Configure > Settings > Audio Input*
  2. *Echo Cancellation*: select *Disabled*
  3. *Noise suppression*: select *Disabled*
  4. *Max. Amplification*: set slider to *1.00*
- TeamSpeak:
  1. Tools -> Options -> Capture
  2. Uncheck: 'Typing attenuation', 'Remove background noise', 'Echo cancellation' and 'Echo reduction (Ducking)'
- Firefox: see [Firefox tweaks#Disable WebRTC audio post processing](../Firefox/Tweaks.md#disable-webrtc-audio-post-processing)
- Steam:
  1. *Settings > Voice > Advanced Options > Show*
  2. Disable the following sliders: *Echo cancellation*, *Noise cancellation*, *Automatic volume/gain control*

### Script for reloading module-echo-cancel

Since the module-echo-cancel is not always needed, or must be reloaded if the source_master or sink_master has changed, it is nice to have a easy way to load or reload the module-echo-cancel.

[Create](../Help/Reading.md#append-add-create-edit) the following script and make it [executable](../Help/Reading.md#make-executable):

`echoCancelEnable.sh`
```
#!/bin/sh
aecArgs="$*"
# If no "aec_args" are passed on to the script, use this "aec_args" as default:
[ -z "$aecArgs" ] && aecArgs="analog_gain_control=0 digital_gain_control=1"
newSourceName="echoCancelSource"
newSinkName="echoCancelSink"

# "module-switch-on-connect" with "ignore_virtual=no" (needs PulseAudio 12 or higher) is needed to automatically move existing streams to a new (virtual) default source and sink.
if ! pactl list modules short | grep "module-switch-on-connect.*ignore_virtual=no" >/dev/null 2>&1; then
	echo Load module \"module-switch-on-connect\" with \"ignore_virtual=no\"
	pactl unload-module module-switch-on-connect 2>/dev/null
	pactl load-module module-switch-on-connect ignore_virtual=no
fi

# Reload "module-echo-cancel"
echo Reload \"module-echo-cancel\" with \"aec_args=$aecArgs\"
pactl unload-module module-echo-cancel 2>/dev/null
if pactl load-module module-echo-cancel use_master_format=1 aec_method=webrtc aec_args=\"$aecArgs\" source_name=$newSourceName sink_name=$newSinkName; then
	# Set a new default source and sink, if module-echo-cancel has loaded successfully.
	pacmd set-default-source $newSourceName
	pacmd set-default-sink $newSinkName
fi
```

To run the script easily from the graphical environment, you can create a [desktop launcher](../Desktop_entries.md) for it.

## Recurrent neural network noise suppression (RNNoise)

Installing the package [noise-suppression-for-voice](https://archlinux.org/packages/?name=noise-suppression-for-voice) will allow real-time noise suppression based on RNNoise: Learning Noise Suppression [\[12\]](https://jmvalin.ca/demo/rnnoise/). Configuration details can be found on the projects Github site [\[13\]](https://github.com/werman/noise-suppression-for-voice).

An alternative is [noisetorch](https://aur.archlinux.org/packages/noisetorch/) (AUR) which is built on top of RNNoise. There is not only input noise cancellation but also an output.
