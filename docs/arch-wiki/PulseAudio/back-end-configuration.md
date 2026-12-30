---
title: "PulseAudio: Back-end configuration"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PulseAudio#Back-end_configuration"
license: "GFDL-1.3-or-later"
categories: ["Sound"]
revision: 861028
updated: "2026-01-13"
part_of: "PulseAudio.md"
---

# PulseAudio: Back-end configuration

## ALSA

> **Warning:** Do **not** attempt to change the ALSA configuration files while using the default PulseAudio configuration. The default configuration grabs the hardware devices directly in order to allow all the on-the-fly configurations using the GUIs. Changes to the ALSA configurations will very likely be ignored by PulseAudio and ALSA applications will break randomly while trying to access an ALSA device already used by PulseAudio. If you intend to change the ALSA configurations, also configure PulseAudio manually to output to your own ALSA device and play nice with your configuration.

If you have applications that do not support PulseAudio explicitly but rely on ALSA, these applications will try to access the sound card directly via ALSA and will therefore bypass PulseAudio. PulseAudio will thus not have access to the sound card any more. As a result, all applications relying on PulseAudio will not be working any more, leading to [this issue](Troubleshooting.md#the-only-device-shown-is-dummy-output-or-newly-connected-cards-are-not-detected). To prevent this, you will need to install the [pulseaudio-alsa](https://archlinux.org/packages/?name=pulseaudio-alsa) package. It contains the necessary `/etc/alsa/conf.d/99-pulseaudio-default.conf` for configuring ALSA to use PulseAudio. Also make sure that `~/.asoundrc` does not exist, as it would override the `/etc/asound.conf` file.

Also install [lib32-libpulse](https://archlinux.org/packages/?name=lib32-libpulse) and [lib32-alsa-plugins](https://archlinux.org/packages/?name=lib32-alsa-plugins) if you run a x86_64 system and want to have sound for 32-bit [multilib](https://wiki.archlinux.org/title/Official_repositories#multilib) programs like [Wine](../Wine.md) and [Steam](../Steam.md).

To prevent applications from using [OSS emulation](../Advanced_Linux_Sound_Architecture.md#oss-emulation) and bypassing PulseAudio (thereby preventing other applications from playing sound), make sure the module `snd_pcm_oss` is not being loaded at boot. If it is currently loaded (`lsmod | grep oss`), disable it by executing:

```
# rmmod snd_pcm_oss
```

### Enable DTS via ALSA

To enable PulseAudio DTS (Digital Theater System) via ALSA install [dcaenc](https://aur.archlinux.org/packages/dcaenc/) (AUR) package and enable it:

`/etc/asound.conf`
```
<confdir:pcm/dca.conf>
```

Finally restart PulseAudio. If experience volume issues with your DTS device and/or PulseAudio, you may fix it by looking for more setting option at [dcaenc's GitLab](https://gitlab.com/patrakov/dcaenc).

### Expose PulseAudio sources, sinks and mixers to ALSA

Although [pulseaudio-alsa](https://archlinux.org/packages/?name=pulseaudio-alsa) contains the necessary configuration file to allow ALSA applications to use PulseAudio's default device, ALSA's `pulse` plugin is more versatile than that:

`~/.asoundrc (or /etc/asound.conf)`
```
# Create an alsa input/output using specific PulseAudio sources/sinks
pcm.pulse-example1 {
    type pulse
    device "my-combined-sink" # name of a source or sink
    fallback "pulse-example2" # if combined not available
}

pcm.pulse-example2 {
    type pulse
    device "other-sound-card" # name of a source or sink
    # example: device "alsa_output.pci-0000_00_1b.0.analog-stereo"
}

# Create an ALSA mixer using specific PulseAudio sources/sinks
# these can be tested with "alsamixer -D pulse-example3"
ctl.pulse-example3 {
    type pulse
    device "my-output" # name of source or sink to control

    # example: always control the laptop speakers:
    # device "alsa_output.pci-0000_00_1b.0.analog-stereo"
    fallback "pulse-example4" # supports fallback too
}

# Mixers also can control a specific source and sink, separately:
ctl.pulse-example4 {
    type pulse
    sink "my-usb-headphones"
    source "my-internal-mic"

    # example: output to HDMI, record using internal
    sink "alsa_output.pci-0000_01_00.1.hdmi-stereo-extra1"
    source "alsa_input.pci-0000_00_1b.0.analog-stereo"
}

# These can override the default mixer (example: for pnmixer integration)
ctl.!default {
    type pulse
    sink "alsa_output.pci-0000_01_00.1.hdmi-stereo-extra1"
    source "alsa_input.pci-0000_00_1b.0.analog-stereo"
}
```

The [source code](https://git.alsa-project.org/?p=alsa-plugins.git;a=tree;f=pulse;hb=HEAD) can be read to know all available options.

### ALSA/dmix without grabbing hardware device

> **Note:** This section describes alternative configuration, which is generally **not** recommended.

You may want to use ALSA directly in most of your applications while still being able to use applications which require PulseAudio at the same time. The following steps allow you to make PulseAudio use dmix instead of grabbing ALSA hardware device.

- Remove the [pulseaudio-alsa](https://archlinux.org/packages/?name=pulseaudio-alsa) package, which provides compatibility layer between ALSA applications and PulseAudio. After this your ALSA applications will use ALSA directly without being hooked by PulseAudio.

- In `/etc/pulse/default.pa`, comment or delete the `load-module module-udev-detect` line and add the following lines:

`/etc/pulse/default.pa`
```
load-module module-alsa-sink device=dmix
load-module module-alsa-source device=dsnoop
```

- *Optional:* If you use [kmix](https://archlinux.org/packages/?name=kmix) you may want to control ALSA volume instead of PulseAudio volume: set `KMIX_PULSEAUDIO_DISABLE=1` as an [environment variable](../Environment_variables.md).

- Now, reboot your computer and try running ALSA and PulseAudio applications at the same time. They both should produce sound simultaneously.
  Use [pavucontrol](https://archlinux.org/packages/?name=pavucontrol) to control PulseAudio volume if needed.

## OSS

There are multiple ways of making OSS-only programs output to PulseAudio:

### ossp

Install the [ossp](https://archlinux.org/packages/?name=ossp) package and [start](../Help/Reading.md#control-of-systemd-units) `osspd.service`.

### padsp wrapper

Programs using OSS can work with PulseAudio by starting it with [padsp(1)](https://man.archlinux.org/man/padsp.1) (included with [libpulse](https://archlinux.org/packages/?name=libpulse)):

```
$ padsp OSSprogram
```

A few examples:

```
$ padsp aumix
$ padsp sox foo.wav -t ossdsp /dev/dsp
```

You can also add a custom wrapper script like this:

`/usr/local/bin/OSSprogram`
```
#!/bin/sh
exec padsp /usr/bin/OSSprogram "$@"
```

Make sure `/usr/local/bin` comes before `/usr/bin` in your `PATH`.

> **Note:** Some applications (e.g. [Factorio](../List_of_games/strategy.md#real-time) with the OSS audio driver) do not work when the `module-udev-detect` has the option `tsched=0`.

## GStreamer

[gst-plugins-good](https://archlinux.org/packages/?name=gst-plugins-good) provides the [pulseaudio](https://gstreamer.freedesktop.org/documentation/pulseaudio/index.html) plugin for applications using [GStreamer](../GStreamer.md).

## OpenAL

OpenAL Soft should use PulseAudio by default, but can be explicitly configured to do so:

`/etc/openal/alsoft.conf`
```
drivers=pulse,alsa
```

## libao

Edit the libao configuration file:

`/etc/libao.conf`
```
default_driver=pulse
```

Be sure to remove the `dev=default` option of the `alsa` driver or adjust it to specify a specific PulseAudio sink name or number.

> **Note:** You could possibly also keep the libao standard of outputting to the `alsa` driver and its default device if you install [pulseaudio-alsa](https://archlinux.org/packages/?name=pulseaudio-alsa) since the ALSA default device then **is** PulseAudio.
