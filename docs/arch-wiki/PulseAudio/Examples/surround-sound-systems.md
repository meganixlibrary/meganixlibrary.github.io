---
title: "PulseAudio/Examples: Surround sound systems"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PulseAudio/Examples#Surround_sound_systems"
license: "GFDL-1.3-or-later"
categories: ["Sound"]
revision: 858325
updated: "2025-12-21"
part_of: "PulseAudio/Examples.md"
---

# PulseAudio/Examples: Surround sound systems

Many people have a surround sound card, but have speakers for just two channels, so PulseAudio cannot really default to a surround sound setup. To enable all of the channels, edit `/etc/pulse/daemon.conf`: uncomment the `default-sample-channels` line (i.e. remove the semicolon from the beginning of the line) and set the value to `6` for a *5.1* setup, or `8` for a *7.1* setup etc.

```
# Default
default-sample-channels=2
# For 5.1
default-sample-channels=6
# For 7.1
default-sample-channels=8
```

If your channels are not correctly mapped or the volume controls for the individual channels do not work as expected in *pavucontrol*, and you have a HDMI and an analog soundcard, then try to add the following line to `/etc/pulse/default.pa`

```
load-module module-combine channels=6 channel_map=front-left,front-right,rear-left,rear-right,front-center,lfe
```

Note that this example is for a 5.1 setup.

After doing the edit, restart PulseAudio.

## Disabling UCM/"HiFi"

Most guides to making surround sound work with PulseAudio will tell you that you need to select the correct surround sound profile for your card/HDMI output, which you can do using the *Configuration* tab in [pavucontrol](https://archlinux.org/packages/?name=pavucontrol). However, you may find that the only profile for your card is "HiFi: Play HiFi quality Music", which is not a surround sound profile. You may then waste far too much time trying to create a profile for your card, or set up udev rules correctly, neither of which will do anything.

What is actually happening here is that you have [alsa-ucm-conf](https://archlinux.org/packages/?name=alsa-ucm-conf) installed, and so PulseAudio is ignoring its own profiles and trying to use [ALSA Use Case Manager](https://www.alsa-project.org/alsa-doc/alsa-lib/group__ucm__conf.html) profiles instead. Unfortunately, if ALSA UCM does not have a useful profile for your card, you are stuck with the default 2-channel "HiFi" instead. Fortunately, you can fix this by switching back to PulseAudio profiles, which default to a surround sound configuration for surround sound capable sound cards/HDMI outputs.

The easiest way to do this is to [edit](../../Systemd.md#editing-provided-units) `/etc/pulse/default.pa` as follows:

```
load-module module-udev-detect use_ucm=0
```

and then [reload](../../Help/Reading.md#control-of-systemd-units) the `pulseaudio.service` [user unit](../../Systemd/User.md).

Your PulseAudio installation will then ignore UCM and use PulseAudio profiles, which, if you have changed your `default-sample-channels` as per the above instructions, will include a surround sound profile that you can use to output surround sound. You can verify by checking the configuration tab in [pavucontrol](https://archlinux.org/packages/?name=pavucontrol), where you should no longer see "HiFi".

## Splitting front/rear

Connect speakers to front analog output and headphones to rear output. It would be useful to split front/rear to separate sinks. Add to `/etc/pulse/default.pa`:

```
load-module module-remap-sink sink_name=speakers sink_properties="device.description='Speakers'" remix=no master=alsa_output.pci-0000_05_00.0.analog-surround-40 channels=2 master_channel_map=front-left,front-right channel_map=front-left,front-right
load-module module-remap-sink sink_name=headphones sink_properties="device.description='Headphones'" remix=no master=alsa_output.pci-0000_05_00.0.analog-surround-40 channels=2 master_channel_map=rear-left,rear-right channel_map=front-left,front-right
```

Make sure to replace `alsa_output.pci-0000_05_00.0.analog-surround-40` with the sound card name shown in `pacmd list-sinks`.

Now you have 2 additional sinks which can be used separately. You can choose 'sink_name' freely, as long as there is no sink with that name already. The 'remix' parameter controls whether the audio should be down-/upmixed to match the channels in the sink.

> **Tip:** If PulseAudio fails with `master sink not found`, comment out the remapping lines, start PulseAudio and verify your card output is set to the one you specified (e.g. analog surround 4.0). Alternatively, try using a [sink index](set-the-default-output-sink.md) instead of a sink name.

## Splitting 7.1 into 5.1+2.0

Similar to the example above, you can also split a 7.1 configuration into 5.1 surround and stereo output devices. Set your card to 7.1 mode, then add the following lines to `/etc/pulse/default.pa`:

```
load-module module-remap-sink sink_name=Surround sink_properties="device.description='Surround'" remix=no master=alsa_output.pci-0000_00_14.2.analog-surround-71 channels=6 master_channel_map=front-left,front-right,rear-left,rear-right,front-center,lfe channel_map=front-left,front-right,rear-left,rear-right,front-center,lfe
load-module module-remap-sink sink_name=Stereo sink_properties="device.description='Stereo'" remix=no master=alsa_output.pci-0000_00_14.2.analog-surround-71 channels=2 master_channel_map=side-left,side-right channel_map=front-left,front-right
```

Make sure to replace `alsa_output.pci-0000_00_14.2` with your sound card name, get it by running `pacmd list-sinks`.

This configuration will use the front/rear/center+lfe (green/black/orange) jacks for the 5.1 sink and the side (grey) jack for the stereo sink. It will also downmix any audio to stereo for the stereo sink, but will not touch the 5.1 output.

> **Tip:** If PulseAudio fails with `master sink not found`, comment out the remapping lines, start PulseAudio and verify your card output is set to analog surround 7.1. Alternatively, try using a [sink index](set-the-default-output-sink.md) instead of a sink name.

## LFE remixing

The low-frequency effects (LFE) or Subwoofer channel is not remixed per default. To enable it, the following needs to be set in `/etc/pulse/daemon.conf`:

`/etc/pulse/daemon.conf`
```
remixing-produce-lfe = yes
remixing-consume-lfe = yes
```

You should also consider to set a proper crossover frequency for the LFE channel. The crossover frequency is the frequency up to which the audio signal is rerouted to the LFE sink. The optimal crossover frequency in Hz depends on the size of all your speakers.

`/etc/pulse/daemon.conf`
```
lfe-crossover-freq = 40-200
```

## Binaural headphones

[ladspa-bs2b](https://aur.archlinux.org/packages/ladspa-bs2b/) (AUR) provides a plugin to simulate surround sound on stereo headphones. To use it, find your headphones with:

`$ pacmd list-sinks | grep -e 'name:'`
```
	name: <alsa_output.pci-0000_00_1b.0.iec958-ac3-surround-51>
	name: <alsa_output.pci-0000_00_1b.0.iec958-ac3-surround-51.equalizer>
	name: <bluez_sink.00_1F_82_28_93_51>
```

Load the plugin (*new* sink_name is up to you, master=*headphone's sink name*):

```
$ pacmd load-module module-ladspa-sink sink_name=binaural master=bluez_sink.00_1F_82_28_93_51 plugin=bs2b label=bs2b control=700,4.5
```

Use [pavucontrol](https://archlinux.org/packages/?name=pavucontrol) to transfer streams to the new sink, or:

```
$ pactl move-sink-input sink-input-id binaural-sink-name
```
