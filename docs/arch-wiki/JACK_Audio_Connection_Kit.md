---
title: "JACK Audio Connection Kit"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/JACK_Audio_Connection_Kit"
license: "GFDL-1.3-or-later"
aliases: ["JACK", "Jack"]
categories: ["Sound"]
revision: 887668
updated: "2026-10-13"
---

# JACK Audio Connection Kit

**Related articles**

- [ALSA](Advanced_Linux_Sound_Architecture.md)
- [PipeWire](PipeWire.md)
- [Professional audio](Professional_audio.md)
- [PulseAudio](PulseAudio.md)
- [Sound system](Sound_system.md)

From [Wikipedia:JACK Audio Connection Kit](https://en.wikipedia.org/wiki/JACK_Audio_Connection_Kit):

JACK Audio Connection Kit (or JACK; a recursive acronym) is a professional sound server daemon that provides real-time, low-latency connections for both audio and MIDI data between applications that implement its API.

## Installation

There are three different implementations of the JACK API: [jack](https://aur.archlinux.org/packages/jack/) (AUR), [jack2](https://archlinux.org/packages/?name=jack2) and [pipewire-jack](https://archlinux.org/packages/?name=pipewire-jack). For an overview, refer to [#Comparison of JACK implementations](JACK_Audio_Connection_Kit.md#comparison-of-jack-implementations).

[Install](Help/Reading.md#installation-of-packages) one of the above packages. For 32-bit application support, also install the [lib32-jack2](https://archlinux.org/packages/?name=lib32-jack2) or [lib32-pipewire-jack](https://archlinux.org/packages/?name=lib32-pipewire-jack) package (respectively) from the [multilib](https://wiki.archlinux.org/title/Official_repositories#multilib) repository.

For the official JACK example-clients and tools [install](Help/Reading.md#installation-of-packages) [jack-example-tools](https://archlinux.org/packages/?name=jack-example-tools).

For an alternative ALSA MIDI support in [jack2](https://archlinux.org/packages/?name=jack2) [install](Help/Reading.md#installation-of-packages) [a2jmidid](https://archlinux.org/packages/?name=a2jmidid).

For [dbus](D-Bus.md) support with [jack2](https://archlinux.org/packages/?name=jack2) [install](Help/Reading.md#installation-of-packages) [jack2-dbus](https://archlinux.org/packages/?name=jack2-dbus).

## Configuration

Depending on your use-case and hardware, the system may need further configuration, to allow a JACK implementation to use additional resources or to function properly.

### Latency

The latency of a running JACK instance (i.e. how much time is spent processing one block of audio) is defined by its `frames per period`/`sample rate` ratio.

When looking at [jackd(1) § ALSA_BACKEND_OPTIONS](https://man.archlinux.org/man/jackd.1#ALSA_BACKEND_OPTIONS) as an example, these parameters are defined by the `-p` and `-r` flags (respectively).

> **Note:** Depending on hardware and system configuration, a very low latency may lead to audio dropouts (aka. Xruns). Start with a reasonably high `frames per period` value of e.g. 1024 for testing the waters and lower as much as possible.

### Realtime scheduling and additional resources

All JACK implementations may make use of elevated realtime scheduling priority, which allows them to make use of the CPU cycles more often than other applications (see e.g. `-P` in [jackd(1) § OPTIONS](https://man.archlinux.org/man/jackd.1#OPTIONS)).

The [realtime-privileges](https://archlinux.org/packages/?name=realtime-privileges) package provides the `realtime` system group, which is permitted elevated `rtprio` and unlimited `memlock` with a [sysctl](Sysctl.md) drop-in configuration file and is permitted to alter the system's `/dev/cpu_dma_latency` file, which may be used by applications to prevent the CPU to use higher [C states](https://en.wikipedia.org/wiki/Advanced_Configuration_and_Power_Interface#Processor_states).

[Install](Help/Reading.md#installation-of-packages) the [realtime-privileges](https://archlinux.org/packages/?name=realtime-privileges) package and [add](Users_and_groups.md#group-management) your user to the `realtime` group to be able to use realtime scheduling priority that is higher than the default.

### Realtime kernel and advanced modifications

A [realtime kernel](Realtime_kernel.md) (such as [linux-rt](https://archlinux.org/packages/?name=linux-rt) or [linux-rt-lts](https://archlinux.org/packages/?name=linux-rt-lts)) may be used in situations where very low latencies are required. Refer to [professional audio](Professional_audio.md) for further information and other advanced modifications.

> **Note:** The JACK upstream suggests that a [realtime kernel](Realtime_kernel.md) is not required by most users [\[1\]](https://jackaudio.org/faq/realtime_vs_realtime_kernel.html).

## Starting the audio graph

The different JACK implementations have varying ways of starting the audio graph.

### Jack

Jack1 only supports starting via the [jackd(1)](https://man.archlinux.org/man/jackd.1) executable or by using one of the graphical frontends, that support starting via the library interface.

### Jack2

Jack2 supports starting via the [jackd(1)](https://man.archlinux.org/man/jackd.1) executable, the `jack_control` script (provided by the [jack2-dbus](https://archlinux.org/packages/?name=jack2-dbus) package), the `jack@.service` [systemd user service](Systemd/User.md) (refer to `/etc/jack/example.conf` for configuration documentation) or by using one of the graphical frontends, that support starting via the library or [dbus](D-Bus.md) interface.

> **Warning:** Only use either [jackd(1)](https://man.archlinux.org/man/jackd.1) or `jackdbus`/ `jack_control` for starting the audio graph. Mixing the two can lead to very confusing results!

### Pipewire-jack

Pipewire's JACK implementation does not provide the [jackd(1)](https://man.archlinux.org/man/jackd.1) executable or dbus integration. The audio graph is started by the `pipewire.service` [systemd user service](Systemd/User.md).

## Comparison of JACK implementations

The following table lists the current implementations of the JACK API and their differing feature sets.

| Name | Maintenance | Language | [SMP](https://en.wikipedia.org/wiki/Symmetric_multiprocessing) support | Jackd executable | Dbus integration | Systemd integration | Firewire support | ALSA MIDI support | Multi soundcard support | Network support |
|---|---|---|---|---|---|---|---|---|---|---|
| [jack](https://aur.archlinux.org/packages/jack/) (AUR) | Inactive | C | No | Yes | No | No | [ALSA](Advanced_Linux_Sound_Architecture.md)/[libffado](https://archlinux.org/packages/?name=libffado) | Builtin | [jack-example-tools](https://archlinux.org/packages/?name=jack-example-tools) | netJACK1/ [jacktrip](https://archlinux.org/packages/?name=jacktrip)/ [zita-njbridge](https://archlinux.org/packages/?name=zita-njbridge) |
| [jack2](https://archlinux.org/packages/?name=jack2) | Active | C/C++ | Yes | Yes | Yes | Yes | [ALSA](Advanced_Linux_Sound_Architecture.md)/[libffado](https://archlinux.org/packages/?name=libffado) | Builtin/ [a2jmidid](https://archlinux.org/packages/?name=a2jmidid) [\[2\]](https://github.com/jackaudio/jack2/issues/362) | Builtin/[jack-example-tools](https://archlinux.org/packages/?name=jack-example-tools) | netJACK2/ [jacktrip](https://archlinux.org/packages/?name=jacktrip)/ [zita-njbridge](https://archlinux.org/packages/?name=zita-njbridge) |
| [pipewire-jack](https://archlinux.org/packages/?name=pipewire-jack) | Active | C/C++ | Yes | No | No | Yes | [ALSA](Advanced_Linux_Sound_Architecture.md) | Builtin | Builtin | [jacktrip](https://archlinux.org/packages/?name=jacktrip)/ [zita-njbridge](https://archlinux.org/packages/?name=zita-njbridge) |

## Comparison of JACK control GUIs

The following table lists control GUIs for JACK and their differing features and levels of support towards the JACK implementations.

| Name | jack1 start/ stop | jack2 start/ stop | pipewire-jack start/ stop | Patchbay | Save graph connections | [new-session-manager](https://archlinux.org/packages/?name=new-session-manager) support |
|---|---|---|---|---|---|---|
| [cadence](https://aur.archlinux.org/packages/cadence/) (AUR) | No | Yes | No | Yes (Catia) | No (LADISH via Claudia is unsupported) | No |
| [carla](https://archlinux.org/packages/?name=carla) | No | No | No | Yes | Yes | Yes |
| [patchage](https://aur.archlinux.org/packages/patchage/) (AUR) | No | No | No | Yes | No | No |
| [patchmatrix](https://archlinux.org/packages/?name=patchmatrix) | No | No | No | Yes | No | No |
| [qjackctl](https://archlinux.org/packages/?name=qjackctl) | Yes | Yes | No | Yes | Yes | No |
| [raysession](https://aur.archlinux.org/packages/raysession/) (AUR) | No | No | No | Yes | Yes | Yes |
| [studio-controls-git](https://aur.archlinux.org/packages/studio-controls-git/) (AUR) | Yes | Yes | No | No | No | No |

## Tips and tricks

> **This article or section needs expansion.** **Reason:** Information on the use of internal clients via [jack-example-tools](https://archlinux.org/packages/?name=jack-example-tools)' `jack_load` is missing. (Discuss in [Talk:JACK Audio Connection Kit](https://wiki.archlinux.org/title/Talk:JACK_Audio_Connection_Kit))

### Applications for interacting with JACK and its audio graph

- **Cadence** — Set of tools useful for audio production. It performs system checks, manages JACK, calls other tools and make system tweaks.
  <https://kx.studio/Applications:Cadence> || [cadence](https://aur.archlinux.org/packages/cadence/) (AUR)

- **Carla** — Fully-featured plugin host, with support for many audio drivers and plugin formats.
  <https://kx.studio/Applications:Carla> || [carla](https://archlinux.org/packages/?name=carla)

- **Jack Mixer** — Multi-channel audio mixer application for the JACK Audio Connection Kit.
  <https://github.com/jack-mixer/jack_mixer> || [jack_mixer](https://archlinux.org/packages/?name=jack_mixer)

- **Patchage** — Modular patch bay for audio and MIDI systems based on JACK and [ALSA](Advanced_Linux_Sound_Architecture.md).
  <https://drobilla.net/software/patchage> || [patchage](https://aur.archlinux.org/packages/patchage/) (AUR)

- **PatchMatrix** — JACK patch bay in flow matrix style.
  <https://git.open-music-kontrollers.ch/~hp/patchmatrix> || [patchmatrix](https://archlinux.org/packages/?name=patchmatrix)

- **QjackCtl** — Simple Qt application to control the JACK sound server daemon.
  <https://qjackctl.sourceforge.io/> || [qjackctl](https://archlinux.org/packages/?name=qjackctl)

- **RaySession** — Audio session manager, with a patch bay and NSM support.
  <https://raysession.tuxfamily.org/> || [raysession](https://aur.archlinux.org/packages/raysession/) (AUR)

- **Studio-Controls** — A JACK audio setup utility with USB device and [PulseAudio](PulseAudio.md) bridges.
  <https://github.com/ovenwerks/studio-controls/> || [studio-controls-git](https://aur.archlinux.org/packages/studio-controls-git/) (AUR)

### Using MIDI devices

JACK can handle one soundcard very well, and an arbitrary number of MIDI devices (connected e.g. via USB). If you start JACK and want to use a MIDI keyboard or a synthesizer or some other pure MIDI device, you have to start JACK with a proper soundcard (one that actually outputs or inputs PCM sound). As soon you have done that, you can connect the MIDI device. E.g. with QjackCtl ([qjackctl](https://archlinux.org/packages/?name=qjackctl)), you click on the connect button and you will find your device listed under JACK-MIDI or ALSA-MIDI, depending on the driver.

For JACK-MIDI, you may want to set the **MIDI Driver** to **seq** or **raw** in QjackCtl *Setup > Settings*. This should make your MIDI device appear under the *MIDI* tab. You can also change the name of the client (from a generic "midi_capture_1" to something more descriptive), if you enable *Setup > Display > Enable client/port aliases* and then *Enable client/port aliases editing (rename)*.

For ALSA-MIDI, make sure to turn on **Enable ALSA Sequencer support** in QjackCtl *Setup > Misc*. This will add the *ALSA* tab in QjackCtl *Connect* window where your MIDI controller will show up.

> **Note:** [jack2](https://archlinux.org/packages/?name=jack2) does not come with bridging support for legacy ALSA MIDI only applications. Therefore [a2jmidid](https://archlinux.org/packages/?name=a2jmidid) is required [until upstream achieves feature parity on this](https://github.com/jackaudio/jack2/issues/362).

For bridging ALSA-MIDI to JACK-MIDI, you may consider using a2jmidid ([a2jmidid](https://archlinux.org/packages/?name=a2jmidid)). The following command will export all available ALSA MIDI ports to JACK MIDI ports:

```
$ a2j_control --ehw && a2j_control --start
```

They will be visible in QjackCtl under the *MIDI* tab labelled "a2j" client. You can automate starting of a2jmidid by adding to QjackCtl *Setup > Options > Execute script after Startup*: `/usr/bin/a2j_control --ehw && /usr/bin/a2j_control --start`

> **Note:** When connecting MIDI keyboard controllers in QjackCtl, make sure to *Expand All* first and connect the desired *Output Ports* (below the *Readable Clients*) to the *Input Ports* (below the *Writable Clients*). As a shortcut, if you select a writable client instead of individual ports as your destination, it should connect all its currently displayed output ports underneath.

- **Q:** What is the difference between JACK-MIDI and ALSA-MIDI?
- **A:** The former has improved timing and sample accurate MIDI event alignment. It extends or may even replace the latter but at this point they both co-exist.

To install some M-Audio MIDI keyboards, you will need the firmware package [midisport-firmware](https://aur.archlinux.org/packages/midisport-firmware/) (AUR). Also, the `snd_usb_audio` module has to be available.

See [USBMidiDevices](https://alsa.opensrc.org/USBMidiDevices) article for more information about specific USB MIDI devices.

### A shell-based example setup

JACK2 can be directly launched with the *jackd* executable, or controlled with the D-Bus-based *jack_control* binary. *jack_control* makes it easy to start and configure JACK2 via a shell script. Note that you must install the [jack2-dbus](https://archlinux.org/packages/?name=jack2-dbus) package to use *jack_control*. For the *a2j_control* commands you also need [a2jmidid](https://archlinux.org/packages/?name=a2jmidid) installed (see [#Using MIDI devices](JACK_Audio_Connection_Kit.md#using-midi-devices) for more information).

Create a shell script that can be executed at X login:

`start_jack.sh`
```
#!/bin/sh

jack_control start
jack_control ds alsa
jack_control dps device hw:HD2
jack_control dps rate 48000
jack_control dps nperiods 2
jack_control dps period 64
sleep 10
a2j_control --ehw
a2j_control --start
sleep 10
qjackctl &
```

The above will start a working JACK instance which other programs can then utilize. Details of each line follow. When discovering your own best configuration, it is helpful to do trial and error using QjackCtl's GUI with a non-D-Bus JACK2 version.

#### Details of the shell-based example setup

```
$ jack_control start
```

Starts JACK if it is not already started.

```
$ jack_control ds alsa
```

Sets JACK to use the ALSA driver set.

```
$ jack_control dps device hw:HD2
```

Sets JACK to use ALSA-compatible sound card named HD2. One can find the names with `cat /proc/asound/cards`. Most ALSA tutorials and default configurations use card numbers, but this can get confusing when external MIDI devices are in use; names make it easier.

```
$ jack_control dps rate 48000
```

Sets JACK to use 48000 khz sampling. Happens to work very well with this card. Some cards only do 44100, many will go much higher. The higher you go, the lower your latency, but the better your card and your CPU have to be, and software has to support this as well.

```
$ jack_control dps nperiods 2
```

Sets JACK to use 2 periods. 2 is right for motherboard, PCI, PCI-X, etc.; 3 for USB.

```
$ jack_control dps period 64
```

Sets JACK to use 64 frames per period. Lower is less latency, but the setting in this script gives 2.67 ms latency, which is nicely low without putting too much stress on the particular hardware this example was built for. If a USB sound system were in use it might be good to try 32. Anything less than 3-4 ms should be fine for realtime synthesis and/or FX, 5 ms is the smallest a human being can detect. QjackCtl will tell you how you are doing; at no-load, which means no clients attached, you will want a max of 3-5% CPU usage, and if you cannot get that without xruns (the red numbers which mean the system cannot keep up with the demands), you will have to improve your hardware.

```
$ sleep 10
```

Wait for the above to settle.

```
$ a2j_control --ehw && a2j_control --start
```

Start the ALSA-to-JACK MIDI bridge. Good for mixing in applications which take MIDI input through ALSA but not JACK.

```
$ sleep 10
```

Wait for the above to settle.

```
$ qjackctl &
```

Load QjackCtl. GUI configuration tells it to run in the system tray. It will pick up the JACK session started by D-Bus just fine, and very smoothly too. It maintains the patchbay, the connections between these applications and any other JACK-enabled applications to be started manually. The patchbay is set up using manual GUI, but connections pre-configured in the patchbay are automatically created by QjackCtl itself when applications are started.

### A GUI-based example setup

This example setup utilizes a more GUI focused configuration and management of JACK

- Install [jack2](https://archlinux.org/packages/?name=jack2) and [jack2-dbus](https://archlinux.org/packages/?name=jack2-dbus).
- Install [qjackctl](https://archlinux.org/packages/?name=qjackctl), and tell your GUI window/desktop system to run it at startup.
- Make sure QjackCtl is told to:
  - use the D-Bus interface,
  - run at startup,
  - save its configuration to the default location,
  - start the JACK audio server on application startup,
  - enable the system tray icon, and
  - start minimized to system tray.
- Reboot.
- After logging in, you will see QjackCtl in your system tray. Left-click on it.
- Tweak settings in the QjackCtl GUI to lower latency. The Frame Size, Frame Buffer, and Bitrate settings all affect latency. Larger frame sizes lower latency, lower frame buffers lower latency, and higher bitrate settings lower latency, but all increase load on the sound card and your CPU. A Latency of about ~5ms is desirable for direct monitoring of instruments or microphones, as the latency begins to become perceptible at higher latencies.

### An alternative GUI-based setup

If you use JACK for demanding tasks, but every now and then, it is possible to suspend a running PulseAudio session with QjackCtl just when you are using it. On a virgin config, modify the *Server prefix* option in the *Settings > Advanced* submenu, so that it states :

```
   pasuspender -- jackd
```

The PulseAudio session should resume fine after you close QjackCtl. Tip courtesy of [this post](https://bbs.archlinux.org/viewtopic.php?pid=1163340#p1163340).

### Playing nice with ALSA

To allow ALSA programs to play while jack is running you must install the jack plugin for ALSA with [alsa-plugins](https://archlinux.org/packages/?name=alsa-plugins).

And enable it by editing (or creating) /etc/asound.conf (system wide settings) to have these lines if you have a simple 2-channel setup:

```
# convert ALSA API over JACK API
# use it with
# % aplay foo.wav

# use this as default
pcm.!default {
    type plug
    slave.pcm "jack"
    hint.description "Jack Audio"
}
```

If you have a different number of output/input channels or your first two channels are not the ones you wish to route audio to, you cannot use the predefined jack pcm source from `/etc/alsa/conf.d/50-jack.conf`, but rather something like:

```
pcm.!jack {
    type jack
    # If "mpv --ao:alsa ..." gives you this error:
    # [ao/alsa] Unable to set buffer time near: Invalid argument
    # uncomment the following to allow non-jack-aligned period size:
    #align_psize = 0
    playback_ports {
        0 system:playback_2
        1 system:playback_3
    }
}

pcm.!default {
    type plug
    slave.pcm "jack"
    hint.description "Jack Audio"
}
```

You need not restart your computer or anything. Just edit the ALSA configuration files, start up jack, and there you go...

Remember to start it as a **user**. If you start it with `jackd -d alsa` as user X, it will not work for user Y.

For another (more robust but definitely more complex) approach, is to configure and use an ALSA loopback device, by loading the `snd-aloop` kernel module, as is described in [this article](https://alsa.opensrc.org/Jack_and_Loopback_device_as_Alsa-to-Jack_bridge). This snd-aloop approach can also be used to bridge [Wine](Wine.md)'s ALSA output to JACK as explained in [\[3\]](https://gamesplusone.com/alsa_to_jack.html).

### GStreamer

GStreamer requires the [gst-plugins-good](https://archlinux.org/packages/?name=gst-plugins-good) package to work with JACK, which contains the jackaudiosink plugin that adds JACK playback support.

Further information (outdated): <https://jackaudio.org/faq/gstreamer_via_jack.html>

### PulseAudio

If you need to keep [PulseAudio](PulseAudio.md) installed (in the event it is required by other packages, like [gnome-settings-daemon](https://archlinux.org/packages/?name=gnome-settings-daemon)), you may want to prevent it from spawning automatically with X and taking over from JACK.

Edit `/etc/pulse/client.conf`, uncomment "autospawn" and set it to "no":

```
;autospawn = yes
autospawn = no
```

*If you want both to play along, see: [PulseAudio/Examples#PulseAudio through JACK](PulseAudio/Examples/pulseaudio-through-jack.md)*

Cadence and other JACK GUI applications are known to write values to `~/.pulse/daemon.conf`. These values override any system-wide defaults enabling unexpected behavior (e.g. flat volumes). Refer to [PulseAudio#Configuration](PulseAudio/configuration.md) on how to update these configurations.

### FireWire

In order to prevent ALSA from messing around with your firewire devices you have to blacklist all firewire related kernel modules. This also prevents PulseAudio from using [IEEE 1394](https://en.wikipedia.org/wiki/IEEE_1394). Create the following file:

`/etc/modprobe.d/alsa-no-jack.conf`
```
blacklist snd-fireworks
blacklist snd-bebob
blacklist snd-oxfw
blacklist snd-dice
blacklist snd-firewire-digi00x
blacklist snd-firewire-tascam
blacklist snd-firewire-lib
blacklist snd-firewire-transceiver
blacklist snd-fireface
blacklist snd-firewire-motu
```

*The list of modules is the most recent available at the time of writing at [ALSA Firewire Improve Repository](https://github.com/takaswie/snd-firewire-improve).*

Now you can unload your loaded firewire modules or reboot.

### Network / remote audio

> **This article or section is out of date.** **Reason:** The section does not cover differences between [jack](https://aur.archlinux.org/packages/jack/) (AUR)/ [jack2](https://archlinux.org/packages/?name=jack2) netJACK implementations and does not cover [zita-njbridge](https://archlinux.org/packages/?name=zita-njbridge) or [jacktrip](https://archlinux.org/packages/?name=jacktrip). (Discuss in [Talk:JACK Audio Connection Kit](https://wiki.archlinux.org/title/Talk:JACK_Audio_Connection_Kit))

JACK can be configured to send audio data over a network to a "master" machine, which then outputs the audio to a physical device. This can be useful to mix audio from a number of "slave" computers without requiring additional cables or hardware mixers, and keeping the audio path digital for as long as possible (as hardware mixers with digital inputs are very rare).

The configuration is very simple, however it requires a network that supports multicast traffic (i.e. IGMP snooping must be enabled on managed network switches), and it requires all machines be running the same JACK major version (JACK1 or JACK2) as the protocols are not interoperable between versions. For JACK2, the `netmanager` module must be loaded:

```
master$ jack_load netmanager -i -c
```

The `-i -c` option tells the netmanager to automatically map any incoming connections to the default audio device. Without this, each incoming connection would have to be manually mapped on each connection. You can use `-i -h` instead to see all available options, however note that the options are printed in the `jackd` server output, the `jack_load` command will not show anything.

On the client, JACK must be started in network mode:

```
slave$ jackd -d net
```

The two machines will connect and on the master the new audio source will be visible:

```
master$ jack_lsp
system:playback_1
system:playback_2
remotehost:from_slave_1
remotehost:from_slave_2
```

If you passed the `-c` option to `jack_load` as above, then the remote system will now be able to play audio.

## Troubleshooting

### "Cannot lock down memory area (Cannot allocate memory)" message on startup

See [Realtime process management#Configuring PAM](Realtime_process_management.md#configuring-pam) and ensure that the user is in the `realtime` [user group](Users_and_groups.md#group-management).

### jack2 and qjackctl errors

Still having the "Cannot allocate memory" and/or "Cannot connect to server socket err = No such file or directory" error(s) when pressing qjackctl's start button?

Please delete `~/.jackdrc`, `~/.config/jack/conf.xml`, `~/.config/rncbc.org/QjackCtl.conf`. Kill *jackdbus* and restart from scratch :) (Thanks to nedko)

Also try running

```
$ fuser /dev/snd/*
```

and check the resulting PID's with

```
$ ps ax | grep [PID here]
```

This will hopefully show the conflicting programs.

### "ALSA: cannot set channel count to 1 for capture" error in logs

Change ALSA input and output channels from 1 to 2

### Crackling or pops in audio

Your CPU or sound card is too weak to handle your settings for JACK. Lower the bitrate, lower the frame size, and raise the frame period in small increments until crackling stops. You can also try changing the sampling rate to 44100 or whatever is natively supported. This allows jack to send audio to the system without having to resample. In [jack2](https://archlinux.org/packages/?name=jack2) with `jack_control`, this is accomplished with

```
jack_control dps rate 44100
```

### No audio

If everything appears to be working - you can visually "see" sound in Jack and other things such as PulseAudio can emit sound, check the maximum sample size supported by your sound card. If your card only supports 16 bit samples then you will hear nothing until you tell Jack not to use large samples:

```
jack_control dps shorts true
```

If you [install](Help/Reading.md#installation-of-packages) [jack-example-tools](https://archlinux.org/packages/?name=jack-example-tools) then you can run `jack_simple_client` to send a test tone to Jack's output.

### Problems with specific applications

#### VLC - no audio after starting JACK

Run VLC and change the following menu options:

- Tools > Preferences
- Show settings: All
- Audio > Output modules > Audio output module: JACK audio output
- Audio > Output modules > JACK: Automatically connect to writable clients (enable)

## See also

- [JACK Wiki](https://github.com/jackaudio/jackaudio.github.com/wiki)
  - [Differences between JACK 1 and JACK2](https://github.com/jackaudio/jackaudio.github.com/wiki/Differences-between-jack1-and-jack2)
- [JACK FAQ](https://jackaudio.org/faq/)
  - [Information on using JACK over network](https://jackaudio.org/faq/netjack.html)
- [a2jmidid source code](https://github.com/jackaudio/a2jmidid)
- [jack1 source code](https://github.com/jackaudio/jack1)
- [jack2 source code](https://github.com/jackaudio/jack2)
- [jack-example-tools source code](https://github.com/jackaudio/jack-example-tools)
- [#jack — JACK IRC channel](ircs://irc.libera.chat/jack)
