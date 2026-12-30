---
title: "PulseAudio/Examples: PulseAudio through JACK"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PulseAudio/Examples#PulseAudio_through_JACK"
license: "GFDL-1.3-or-later"
categories: ["Sound"]
revision: 858325
updated: "2025-12-21"
part_of: "PulseAudio/Examples.md"
---

# PulseAudio/Examples: PulseAudio through JACK

The [JACK Audio Connection Kit](../../JACK_Audio_Connection_Kit.md) is popular for audio work, and is widely supported by Linux audio applications. It fills a similar niche as PulseAudio, but with more of an emphasis on professional audio work. It can offer lower latency audio monitoring along with greater control of input and output of multi-i/o sound devices.

## The KXStudio method

JACK now has native features for bridging between ALSA, PulseAudio, and JACK. This will allow you to simultaneously have JACK and PulseAudio running with both outputting at the same time, with no configuration editing or terminal commands required.

If you have [qjackctl](https://archlinux.org/packages/?name=qjackctl) installed, make sure that it is not running (it might be running minified in the system tray). Also ensure that no `jackd` process is running (use `ps xw | grep jackd` in a terminal to check).

Install [cadence](https://aur.archlinux.org/packages/cadence/) (AUR), as well as [pulseaudio-jack](https://archlinux.org/packages/?name=pulseaudio-jack). Once installed and started, *JACK Bridges* configuration is found in the bottom right of the Cadence window. Set *ALSA Audio > Bridge Type* to *ALSA -> PulseAudio -> JACK (Plugin)*, then start JACK and enable the PulseAudio bridge. Make sure in *pavucontrol* that all output devices besides the JACK sink are muted, and all input devices besides the JACK input are muted. Now PulseAudio programs should begin outputting to JACK.

If PulseAudio is not running, Cadence will try to start its own PulseAudio instance, so you should either [start](../../Help/Reading.md#control-of-systemd-units) the `pulseaudio.service` [user unit](../../Systemd/User.md) before starting Cadence or [stop](../../Help/Reading.md#control-of-systemd-units) the `pulseaudio.socket` user unit to prevent conflicts.

## The manual sink configuration method

This configuration provides a method of allowing JACK and PulseAudio to run at the same time and output to each other. It uses manual configuration of the systems that bridge between JACK and PulseAudio. This configuration has no reliance on scripts or commands and is entirely based in configuration.

This configuration only works with [jack2-dbus](https://archlinux.org/packages/?name=jack2-dbus) (use *jackdbus* or *jack_control* to start JACK).

To use this configuration, just install the [pulseaudio-jack](https://archlinux.org/packages/?name=pulseaudio-jack) package. `/etc/pulse/default.pa` is already configured to load the modules in [pulseaudio-jack](https://archlinux.org/packages/?name=pulseaudio-jack) if they are present. If you want to be sure, open the file and look for the line:

```
load-module module-jackdbus-detect options
```

Where `options` can be any options supported by this module, usually `channels=2`.

As described on the [JACK DBus packaging](https://github.com/jackaudio/jackaudio.github.com/wiki/JACK-DBus-packaging) page:

*Server auto-launching is implemented as D-Bus call that auto-activates JACK D-Bus service, in case it is not already started, and starts the JACK server. Correct interaction with PulseAudio is done using a D-Bus based audio card "acquire/release" mechanism. When JACK server starts, it asks this D-Bus service to acquire the audio card and PulseAudio will unconditionally release it. When JACK server stops, it releases the audio card that can be grabbed again by PulseAudio.*

`module-jackdbus-detect.so` dynamically loads and unloads `module-jack-sink` and `module-jack-source` when *jackdbus* is started and stopped.

If PulseAudio sound does not work, check with *pavucontrol* to see if the relevant programs appear in the *Playback* tab. If not, add the following to `~/.asoundrc` or `/etc/asound.conf` to redirect ALSA to PulseAudio:

```
pcm.pulse {
    type pulse
}

ctl.pulse {
    type pulse
}

pcm.!default {
    type pulse
}

ctl.!default {
    type pulse
}
```

If it still does not work, check with *pavucontrol* in the *Playback* tab and make sure the relevant programs are outputting to PulseAudio JACK Sink instead of your audio card (which JACK has control of, so it will not work). Also ensure that in the JACK graph the PulseAudio JACK Source is connected to the system audio output.

## The shell script method

This method allows JACK and PulseAudio to output at the same time. It mostly relies on shell scripts that are automatically run by QjackCtl to manage aspects of how the JACK sinks and PulseAudio behave.

The basic idea is that killing PulseAudio is a bad idea because it may crash any applications using PulseAudio and disrupt any audio playing.

The flow of how this setup works:

1. PulseAudio releases the sound card
2. JACK grabs sound card and starts up
3. script redirects PulseAudio to JACK
4. manually send PulseAudio applications to JACK output (*pavucontrol* may come in helpful for this)
5. use JACK programs etc
6. via script, stop redirecting PulseAudio to JACK
7. stop JACK and release sound card
8. PulseAudio grabs sound card and reroutes audio to it directly

Open *QjackCtl > Setup > Options* and set up these scripts (do not forget to make them [executable](../../Help/Reading.md#make-executable)):

*Execute script on Startup:*

`pulse-jack-pre-start.sh`
```
#!/bin/sh
pacmd suspend true
```

*Execute script after Startup:*

`pulse-jack-post-start.sh`
```
#!/bin/sh
pactl load-module module-jack-sink channels=2
pactl load-module module-jack-source channels=2
pacmd set-default-sink jack_out
pacmd set-default-source jack_in
```

*Execute script on Shutdown:*

`pulse-jack-pre-stop.sh`
```
#!/bin/sh
SINKID=$(LC_ALL=C.UTF-8 pactl list | grep -B 1 "Name: module-jack-sink" | grep Module | sed 's/[^0-9]//g')
SOURCEID=$(LC_ALL=C.UTF-8 pactl list | grep -B 1 "Name: module-jack-source" | grep Module | sed 's/[^0-9]//g')
pactl unload-module $SINKID
pactl unload-module $SOURCEID
sleep 5
```

*Execute script after Shutdown:*

`pulse-jack-post-stop.sh`
```
#!/bin/sh
pacmd suspend false
```

## The PulseAudio kill method

This method relies on shell scripts to automatically stop PulseAudio when JACK is started, and automatically restart it when JACK is stopped. This will result in lower CPU usage than having both running, but can cause errors in already running PulseAudio application and does not allow simultaneous output of both.

Open *QjackCtl > Setup > Options* and set up these scripts (do not forget to make them [executable](../../Help/Reading.md#make-executable)):

*Execute script on Startup:*

`jack-startup.sh`
```
#!/bin/sh
# Stop PulseAudio clients (for example PulseAudio system tray)
killall pasystray

# And stop PulseAudio before starting JACK
systemctl --user stop pulseaudio.{service,socket}
```

*Execute script after Shutdown:*

`jack-shutdown.sh`
```
#!/bin/sh
# Start PulseAudio after stopping JACK
systemctl --user start pulseaudio.{service,socket}

# And start PulseAudio clients (for example PulseAudio system tray)
pasystray &
```

## Troubleshooting

### When JACK is started, Firefox, Chrome and other applications stop playing video and audio

Firefox/Chrome/etc. is using PulseAudio soundcard sink instead of the JACK sink. Open `pavucontrol` and on the *Playback* tab switch all audiostreams from something like "Built-in Audio Analog Stereo" to something like "Jack sink (PulseAudio JACK Sink)".

### After starting JACK, the sound from PulseAudio becomes distorted

In QjackCtl click *Setup* and on the *Settings* tab, *Parameters* subtab untick *Realtime*. In addition, tweaking *Sample Rate*, *Frames/Period* and *Period/Buffer* may help. Look for latency in the bottom right corner, as you still want minimal latency for audio production. Also, *Sample Rate* should probably match one of the rates supported by your audio interface (`cat /proc/asound/cardN/codec\#M` and look for `rates`, there could be multiple occurrences).
