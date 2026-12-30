---
title: "Professional audio"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Professional_audio"
license: "GFDL-1.3-or-later"
aliases: ["Pro audio", "Pro-audio"]
categories: ["Sound"]
revision: 858313
updated: "2025-12-21"
---

# Professional audio

**Related articles**

- [/Development](Professional_audio/Development.md)
- [/Examples](Professional_audio/Examples.md)
- [/Hardware](Professional_audio/Hardware.md)
- [JACK](JACK_Audio_Connection_Kit.md)
- [PipeWire](PipeWire.md)
- [Sound system](Sound_system.md)
- [Realtime kernel](Realtime_kernel.md)
- [envy24control](Envy24control.md)

This article describes how to configure your system for [multitrack recording](https://en.wikipedia.org/wiki/Multitrack_recording#With_computers), mixing and playing back audio as well as using it to synthesize and generate sounds. Those activities are subsumed under the term [professional audio](https://en.wikipedia.org/wiki/Professional_audio) *(pro audio)* and typically require [low latency](https://en.wikipedia.org/wiki/Latency_%28audio%29) performance.

Most applications do not need as much high-end hardware, compared to video production or gaming. For more information, refer to [The Right Computer System for Digital Audio](https://manual.ardour.org/setting-up-your-system/the-right-computer-system-for-digital-audio/).

> **Tip:** If you are looking for a guide on how to actually make music on [GNU/Linux](https://en.wikipedia.org/wiki/GNU/Linux_naming_controversy), search the [LinuxMusicians](https://linuxmusicians.com) forums.

## Getting started

[Advanced Linux Sound Architecture](Advanced_Linux_Sound_Architecture.md) (ALSA) is part of the Linux [kernel](Kernel.md) and used for [drivers and low-level interface](Sound_system.md#drivers-and-low-level-interfaces) on [Arch Linux](https://wiki.archlinux.org/title/Arch_Linux) as the default [sound system](Sound_system.md). [ALSA](Advanced_Linux_Sound_Architecture.md) should work out of the box with a default Arch Linux installation. If this is not the case, you must solve the problem before going any further.

**Have I set up sound properly?**

```
$ speaker-test
```

See [ALSA](Advanced_Linux_Sound_Architecture.md) for troubleshooting.

A vanilla Arch Linux kernel is sufficient for low latency operation in most use cases. [#Optimizing system configuration](Professional_audio.md#optimizing-system-configuration) will be necessary only if you are experiencing audio drop-outs (also known as glitches) or if you need (or want) to reach ultra-low latency operations.

To finish with optimizations, these ultra low latency operations may require you to set up a [#Realtime kernel](Professional_audio.md#realtime-kernel).

Although some pro audio software can work with ALSA directly, most of the [#Applications](Professional_audio.md#applications) mentioned later are JACK Audio Connection Kit or [JACK](JACK_Audio_Connection_Kit.md) clients. Therefore, you will need to install and setup one of the available [sound servers](Sound_system.md#sound-servers) which are outlined soon.

> **Tip:** However, if you are new to Arch Linux, just finished the [Installation guide](https://wiki.archlinux.org/title/Installation_guide) and cannot wait to actually start making music, [install](Help/Reading.md#installation-of-packages) the [pro-audio](https://archlinux.org/groups/x86_64/pro-audio/) [package group](https://wiki.archlinux.org/title/Meta_package_and_package_group) as well as [realtime-generic-setup](https://aur.archlinux.org/packages/realtime-generic-setup/) (AUR) and reboot. Refer to the [#PipeWire-only](Professional_audio.md#pipewire-only) section for a quick setup and find your [#Applications](Professional_audio.md#applications) for music and sound production.

## Choosing a sound server

Sound hardware cannot play back sound from more than one application simultaneously. While [ALSA](Advanced_Linux_Sound_Architecture.md) can theoretically be configured to [mix applications in software](Advanced_Linux_Sound_Architecture.md#software-mixing) this is typically left to a [sound server](Sound_system.md#sound-servers).

As ALSA alone cannot achieve low latencies easily and cannot synchronise multiple audio applications to play on time, starting all at the same time, at the same tempo, etc., and as it can not share audio flux between applications simply by connecting all its clients together, you need not just any sound server, but professional audio class one:

- [PipeWire](PipeWire.md) is a replacement of [JACK](JACK_Audio_Connection_Kit.md) and [PulseAudio](PulseAudio.md) at the same time for the audio part. It also handles video routing, which is not described in this article.
  > **Note:** It is not clear, if PipeWire should be considered as a good candidate for a daily use only and [not for professional audio](https://linuxmusicians.com/viewtopic.php?p=154049&sid=3fdd50d4d87c966adeaabc644c9547be#p154049) use cases.

- [JACK Audio Connection Kit](JACK_Audio_Connection_Kit.md) (JACK) has been developed with all the needs of professional audio and has been in use all over the world for many years and is therefore very stable and mature. Most of professional audio applications are written for the JACK API.

The sound server setup strongly depends on the use case as well as on the workflow and capabilities of some application interaction. JACK was designed to share audio between applications and access an audio device simultaneously by providing the synchronous execution of clients while maintaining constant low latency. Its PipeWire replacement provides a sufficient server for most of the use cases.

This layout illustrates a layer model of the sound server setups to be discussed:

```
 #PipeWire-only       #PipeWire-as-JACK-Client       #JACK-only
┌──────────────┐          ┌──────────────┐        ┌──────────────┐
│ Applications │          │ Applications │        │ Applications │
├──────────────┤          ├──────────────┤        ├──────────────┤
│   PipeWire   │          │ PipeWire+JACK│        │     JACK     │
├──────────────┤          ├──────────────┤        ├──────────────┤
│     ALSA     │          │     ALSA     │        │     ALSA     │
└──────────────┘          └──────────────┘        └──────────────┘
```

### PipeWire-only

The newer [PipeWire](PipeWire.md) framework replaces JACK as well as other sound servers for the sake of simplicity. Thus, it is recommended to first go for a *PipeWire-only* setup implementing support for [JACK clients](PipeWire.md#jack-clients) by installing [pipewire-jack](https://archlinux.org/packages/?name=pipewire-jack) and using the vanilla Arch Linux kernel.

For pro audio use, you also have to select the [Pro Audio](PipeWire.md#configuration) profile installing and using [pavucontrol](https://archlinux.org/packages/?name=pavucontrol), PulseAudio's mixer.

### PipeWire-as-JACK-Client

[PipeWire](PipeWire.md) can also be used as a JACK client by installing [pipewire-jack-client](https://archlinux.org/packages/?name=pipewire-jack-client). This is explained in [PipeWire#Run PipeWire on top of native JACK](PipeWire.md#run-pipewire-on-top-of-native-jack).

### JACK-only

The principle of [versatility](https://wiki.archlinux.org/title/Arch_Linux#Versatility) allows you to employ JACK and the [#Realtime kernel](Professional_audio.md#realtime-kernel) with [#Optimizing system configuration](Professional_audio.md#optimizing-system-configuration) to achieve low latencies for advanced use cases known as *JACK-only* setup. Using JACK as the only sound server requires any software, that is intended for interaction and audio device access, to run as a JACK client.

Unfortunately, popular desktop applications such as [Firefox](Firefox.md) or most games either dropped JACK support or never implemented it. For that reason this setup should be used for a dedicated pro audio system where non-JACK software can be neglected. If you still need to use software that cannot connect to JACK, refer to [Professional audio/Examples#Advanced sound server setups](Professional_audio/Examples.md#advanced-sound-server-setups) after following the setup described here. Before installing and running JACK you should ensure it can access your audio device.

**Is PulseAudio or something else grabbing my device?**

```
$ lsof +c 0 /dev/snd/pcm* /dev/dsp*
```

or

```
$ fuser -fv /dev/snd/pcm* /dev/dsp*
```

If your audio device is not listed, it may be used by PulseAudio (which was probably installed as dependency of another application). Remove those alongside PulseAudio, if you are not intending to use [Professional audio/Examples#PulseAudio+JACK](Professional_audio/Examples.md#pulseaudiojack) in order to make PulseAudio release your audio device.

As JACK version 1 is planned to be "slowly phased out" [\[1\]](https://github.com/jackaudio/jackaudio.github.com/wiki/Differences-between-jack1-and-jack2#which-one-should-i-choose), does not support [Symmetric Multiprocessing (SMP)](https://en.wikipedia.org/wiki/Symmetric_multiprocessing), lacks [D-Bus](D-Bus.md) and [systemd](Systemd.md) integration, you would want to use version 2 which is available as the [jack2](https://archlinux.org/packages/?name=jack2) package. If you are going to use a [JACK control GUI](JACK_Audio_Connection_Kit.md#comparison-of-jack-control-guis) or a [systemd user service](Systemd/User.md) for [starting the audio graph](JACK_Audio_Connection_Kit.md#starting-the-audio-graph), also install [jack2-dbus](https://archlinux.org/packages/?name=jack2-dbus).

*More details in [JACK Audio Connection Kit#Comparison of JACK implementations](JACK_Audio_Connection_Kit.md#comparison-of-jack-implementations)*

The article on JACK describes a [GUI-based](JACK_Audio_Connection_Kit.md#a-gui-based-example-setup) and a [shell-based](JACK_Audio_Connection_Kit.md#a-shell-based-example-setup) example setup as a point of reference for your own scenario. Parameter values of JACK are discussed in detail in the [#JACK parameters](Professional_audio.md#jack-parameters) section and may depend on other system factors covered by the [#Optimizing system configuration](Professional_audio.md#optimizing-system-configuration) section below.

## JACK parameters

> **Note:** The following guidelines should support finding best possible parameter values for running JACK without audio drop-outs ([xruns](https://alsa.opensrc.org/Xruns)) when using the [#JACK-only](Professional_audio.md#jack-only) or [/Examples#PulseAudio+JACK](Professional_audio/Examples.md#pulseaudiojack) sound server setup type. Due to differences depending on the hardware, whether a [#Realtime kernel](Professional_audio.md#realtime-kernel) is used or not, and if [#Optimizing system configuration](Professional_audio.md#optimizing-system-configuration) is applied, there is no general preset.

The aim here is to find the best possible combination of buffer size and periods, given the hardware you have. **Frames/Period = 256** is a sane starter. For onboard and USB devices, try **Periods/Buffer = 3** before lowering both values. Commonly used values are: 256/3, 256/2, 128/3, 128/2.

Also, the sample rate must match the hardware sample rate. To check what sample and bit rates your device supports:

```
$ cat /proc/asound/card0/codec#0
```

Replace *card0* and *codec#0* depending on what you have. You will be looking for **rates** or *VRA* in **Extended ID**. A common sample rate across many of today's devices is **48000 Hz**. Others common rates include 44100 Hz, 96000 Hz and 192000 Hz.

Almost always, when recording or sequencing with external gear is concerned, **realtime** is a must. Also, you may like to set maximum priority (at least 10 lower than system limits defined in `/etc/security/limits.d/99-realtime-privileges.conf`; the highest is for the device itself).

Start jack with the options you just found out:

```
$ /usr/bin/jackd -R -P89 -dalsa -dhw:0 -r48000 -p128 -n2
```

[qjackctl](https://archlinux.org/packages/?name=qjackctl), [cadence](https://aur.archlinux.org/packages/cadence/) (AUR), [patchage](https://aur.archlinux.org/packages/patchage/) (AUR) and [studio-controls-git](https://aur.archlinux.org/packages/studio-controls-git/) (AUR) can all be used to as GUIs to monitor JACK's status and simplify its configuration.

> **Note:** Once you set up JACK, try different audio applications to test your configuration results. For example, do not spend days trying to troubleshoot JACK xrun issues with [LMMS](LMMS.md) if the problem is with the latter.

*Further reading: [Linux Magazine article (2006)](https://www.linux-magazine.com/content/download/63041/486886/version/1/file/JACK_Audio_Server.pdf) for basic understanding on JACK parameter finding*

## Latency verification

JACK parameters are most significant for controlling the [round-trip delay](https://en.wikipedia.org/wiki/Round-trip_delay) (RTD). In the context of this article that is the overall time it takes for an audio signal to be recorded, processed and played back. The next subsection deals with theoretical background on the sources of latency adding up to the RTD. If you are already familiar with that, you can go to [#Measuring latency](Professional_audio.md#measuring-latency) to verify your RTD or skip this section completely.

### Latency sources

Consider a typical recording situation of a singer performance. The voice is being captured with a microphone as it propagates trough the air with the [speed of sound](https://en.wikipedia.org/wiki/Speed_of_sound). An [analog-to-digital-conversion](https://en.wikipedia.org/wiki/Analog-to-digital_conversion) enables the electrical signal to be recorded by a computer for [digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing). Finally, a [digital-to-analog conversion](https://en.wikipedia.org/wiki/Digital-to-analog_conversion) returns the signal to be played back at the singer's headphones for monitoring similar to [stage monitor system](https://en.wikipedia.org/wiki/Stage_monitor_system) usage.

In that voice recording situation there are five significant [latency sources](https://wiki.linuxaudio.org/wiki/jack_latency_tests#latency_sources) constructing the RTD and occuring in the following order:

1. Sound propagation through the air from the mouth of the singer
2. Analog-to-digital conversion
3. Digital signal processing
4. Digital-to-analog conversion
5. Sound propagation through the air to the ear of the singer

The first and last latency source is hard to change as a particular distance is technically necessary to create an intended sound during recording or playback, respectively. Additionally, when using closer miking for capturing and headphones for monitoring both sound propagation latencies are typically within the range of a few microseconds which is not noticeable by humans. Thus, an objective for RTD minimization is to reduce the other sources of latency.

### Conversion latency

In theory JACK maintains a constant low latency by using fixed values (frames, periods, sample rate) for [sampling](https://en.wikipedia.org/wiki/Sampling_%28signal_processing%29) and [buffering](https://en.wikipedia.org/wiki/Buffer_%28telecommunication%29) of audio to be converted analog-to-digital and vice versa. The latency occurring in the capturing process is described by the following equation:

**Lc = n / f**

**Lc**: Capture latency in milliseconds (ms), **n**: Frames or buffer (multiples of 2, starting at 16), **f**: Sample rate in Hertz (Hz).

The playback latency is also employing the periods value:

**Lp = n \* p / f**

**Lp**: Playback latency in milliseconds (ms), **n**: Frames or buffer (multiples of 2, starting at 16), **p**: Periods, **f**: Sample rate in Hertz (Hz).

As already stated before, the capabilities of the audio interface define working combinations. You have to trial and error to find a setup. Sure, it is a trade-off between xrun prevention and achieving low latency, but recent audio interfaces can be used at high sample rates (up to 192 kHz) to deal with that requirement. The audio flux of JACK clients in the digital domain is about zero and thus, negligible for latency measurements [\[2\]](https://man.archlinux.org/man/jackd.1).

See [FramesPeriods](https://www.alsa-project.org/main/index.php/FramesPeriods) in the ALSA wiki for more information.

### Measuring latency

Once you have set up [#JACK parameters](Professional_audio.md#jack-parameters) you might want to verify the RTD described above. For example, using a frames or buffer size of **n = 128**, a periods value of **p = 2**, and a sample rate of **f = 48000** results in a capture latency of about **Lc = 2,666... ms** and a playback latency of about **Lp = 5,333... ms** summing up to a total round-trip delay of **RTD = 8 ms**.

> **Note:** This latency value is comparable to a typical monitoring situation on stage using speakers with a distance to the performer's ear ranging between 2 m and 3 m according to the equation for the [speed of sound in air](https://en.wikipedia.org/wiki/Speed_of_sound#Speed_of_sound_in_ideal_gases_and_air). Performers experienced with on stage monitoring are typically used to such latencies.

The [jack_delay](https://archlinux.org/packages/?name=jack_delay) utility by Fons Adriaensen measures RTD by emitting test tones out a playback channel and capturing them again at a capture channel for measuring the phase differences to estimate the round-trip time the signal has taken through the whole chain. Use an appropriate cable to connect an input and output channel of your audio device or put a speaker close to a microphone as described by [JACK Latency tests](https://wiki.linuxaudio.org/wiki/jack_latency_tests#measuring_roundtrip_latency_with_jack_delay).

For example, running `jack_delay` for a JACK-only setup using a cable connection between the ports **playback_1** and **capture_1** (the description may differ depending on your hardware) to close the loop, as well as the values discussed before yields the following insights:

`$ jack_delay -O system:playback_1 -I system:capture_1`
```
capture latency  = 128
playback_latency = 256
Signal below threshold...
Signal below threshold...
Signal below threshold...
  422.507 frames      8.802 ms total roundtrip latency
       extra loopback latency: 38 frames
       use 19 for the backend arguments -I and -O
  422.507 frames      8.802 ms total roundtrip latency
       extra loopback latency: 38 frames
       use 19 for the backend arguments -I and -O
  422.506 frames      8.802 ms total roundtrip latency
       extra loopback latency: 38 frames
       use 19 for the backend arguments -I and -O
  422.507 frames      8.802 ms total roundtrip latency
       extra loopback latency: 38 frames
       use 19 for the backend arguments -I and -O
<output omitted>
```

As the output indicates further optimization of JACK can be done by using the parameters `-I 19` and `-O 19` to compensate for the reported extra loopback latency in the chain:

```
$ /usr/bin/jackd -R -P89 -dalsa -dhw:0 -r48000 -p128 -n2 -I19 -O19
```

*More details can be found in the Ardour Manual page about [latency and latency compensation](https://manual.ardour.org/synchronization/latency-and-latency-compensation/).*

## Realtime kernel

> **This article or section needs expansion.** **Reason:** Real-time kernel support was merged into [Linux 6.12](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=baeb9a7d8b60b021d907127509c44507539c15e5). How does it affect this section? (Discuss in [Talk:Professional audio](https://wiki.archlinux.org/title/Talk:Professional_audio))

"[Realtime](https://en.wikipedia.org/wiki/Real-time)" in the context of an operating system is [defined](https://www.iso.org/obp/ui/#iso:std:iso-iec:2382:ed-1:v1:en) that the results of a computation are available within a fixed period of time. Only in a broader sense does it mean "time running simultaneously with reality", for example, that a sound is produced immediately in response to musical user input. The latter is called "low latency" and its setup is one of the main goals of this article.

Since a while ago, the stock Linux kernel (with `CONFIG_PREEMPT=y`, [default](https://gitlab.archlinux.org/archlinux/packaging/packages/linux/-/blob/main/config) in Arch Linux vanilla kernel) has proven to be adequate for low latency operation. Latency in an operating system context is the time between the moment an interrupt occurs in hardware, and the moment the corresponding interrupt-thread gets running. Unfortunately, some device drivers can introduce higher latencies. So depending on your hardware, drivers, and requirements, you might want a kernel with [hard realtime](https://en.wikipedia.org/wiki/Real-time_computing#Criteria_for_real-time_computing) capabilities.

### Pros and cons

The [RT_PREEMPT](https://wiki.linuxfoundation.org/realtime/documentation/technical_details/start) patch by Ingo Molnar and Thomas Gleixner is an interesting option for hard and firm realtime applications, reaching from professional audio to industrial control. Most audio-specific Linux distributions ships with this patch applied. A realtime-preemptible kernel will also make it possible to tweak priorities of IRQ handling threads and help ensure smooth audio almost regardless of the load.

> **Note:** Currently, there are [known limitations](https://wiki.linuxfoundation.org/realtime/documentation/known_limitations) for using a realtime kernel with other specific applications typically related to [Virtualization](Category/Virtualization.md) (such as [Xen](Xen.md) and [KVM](KVM.md)). If you also need those capabilities, consider installing the realtime kernel in addition to the vanilla Arch Linux kernel and creating a second [boot loader](Arch_boot_process.md#boot-loader) entry for booting the appropriate kernel on demand.

### Installation

[Install](Help/Reading.md#installation-of-packages) either the [linux-rt](https://archlinux.org/packages/?name=linux-rt) or [linux-rt-lts](https://archlinux.org/packages/?name=linux-rt-lts) package.

### Compilation

If you are going to [compile your own kernel](Kernel.md#compilation) as a [realtime kernel](Realtime_kernel.md), remember that removing modules/options does not equate to a "leaner and meaner" kernel. It is true that the size of the kernel image is reduced, but in today's systems it is not as much of an issue as it was back in **1995**.

See [HOWTO setup Linux with PREEMPT_RT properly](https://wiki.linuxfoundation.org/realtime/documentation/howto/applications/preemptrt_setup) for further general instructions.

In any way, you should also ensure that:

- **Timer Frequency** is set to **1000Hz** (`CONFIG_HZ_1000=y`; if you do not do *MIDI* you can ignore this)
- **APM** is **DISABLED** (`CONFIG_APM=n`; Troublesome with some hardware - default in x86_64)

If you truly want a slim system, we suggest you go your own way and deploy one with *static /devs*. You should, however, set your CPU architecture. Selecting "Core 2 Duo" for appropriate hardware will allow for a good deal of optimisation, but not so much as you go down the scale.

General issue(s) with (realtime) kernels:

- Hyperthreading (if you suspect, disable in [UEFI](Unified_Extensible_Firmware_Interface.md) settings)

## Optimizing system configuration

> **Note:**
> - Optimisation is not a silver bullet—the effect hardly depends on your environment: while for some systems and setups a higher level of optimization is necessary, for most users this will not be the case. Try a standard setup with the vanilla Arch Linux kernel first; consider optimization if you are not satisfied with your current results only—e.g. if you believe your latencies or system stability could be improved.
> - Be creative, try different settings.
> - Measurement is the only source of trust—**always measure before and after**.

You may want to consider the following system optimizations:

- Setting the [CPU frequency scaling](CPU_frequency_scaling.md) governor to *performance*.
- [Configuring pam_limits](Realtime_process_management.md#configuring-pam) (e.g. by installing [realtime-privileges](https://archlinux.org/packages/?name=realtime-privileges) and adding your user to the `realtime` group).
- Using the `threadirqs` [kernel parameter](Kernel_parameters.md) (consult [\[3\]](https://docs.kernel.org/admin-guide/kernel-parameters.html) for reference) - enforced by default by the [realtime kernel](Realtime_kernel.md).
- Using the [realtime kernel](Realtime_kernel.md).
- Add `noatime` to [fstab](Fstab.md) (see [Improving performance#Mount options](Improving_performance.md#mount-options)).
- Increasing the highest requested RTC interrupt frequency (default is 64 Hz) by [running the following at boot](Systemd/FAQ.md#how-can-i-make-a-script-start-during-the-boot-process):

```
# echo 2048 > /sys/class/rtc/rtc0/max_user_freq
# echo 2048 > /proc/sys/dev/hpet/max-user-freq
```

- Reducing [swappiness](https://en.wikipedia.org/wiki/Paging#Swappiness)—*swap frequency*, set to `60` by default—to e.g. `10` will make the system wait much longer before trying to swap to disk. More precisely, it makes the kernel to prefer keeping all applications in RAM instead of swapping *background* applications out. This can be done on the fly with `sysctl vm.swappiness=10`—see [sysctl(8)](https://man.archlinux.org/man/sysctl.8)—or set up permanently using a configuration file—see [sysctl.d(5)](https://man.archlinux.org/man/sysctl.d.5)—such as:

`/etc/sysctl.d/90-swappiness.conf`
```
vm.swappiness = 10
```

- Increasing the maximum watches on files (defaults to `524288`) to e.g. `600000`, that *inotify* keeps track of for your user, can help with applications, that require many file handles (such as [DAWs](List_of_applications/Multimedia/audio/digital-audio-workstations.md)). This again can be done on the fly with `sysctl fs.inotify.max_user_watches=600000` or in a dedicated configuration file:

`/etc/sysctl.d/90-max_user_watches.conf`
```
fs.inotify.max_user_watches = 600000
```

You may also want to maximize the PCI latency timer of the PCI sound card and raise the latency timer of all other PCI peripherals (default is 64).

```
$ setpci -v -d *:* latency_timer=b0
# setpci -v -s $SOUND_CARD_PCI_ID latency_timer=ff
```

E.g. `SOUND_CARD_PCI_ID=03:00.0`.

The SOUND_CARD_PCI_ID can be obtained like so:

`$ lspci -nnd ::04xx`
```
03:00.0 Multimedia audio controller [0401]: Creative Labs SB Audigy [1102:0004] (rev 05)
03:01.0 Multimedia audio controller [0401]: VIA Technologies Inc. VT1720/24 [Envy24PT/HT] PCI Multi-Channel Audio Controller [1412:1724] (rev 01)
```

## Tips and tricks

- Disable Wi-Fi and close any programs that do not need to be open when recording such as browsers. Many have reported disabling Wi-Fi has led to more reliable JACK performance.

- Some USB audio hardware is known not to work properly when plugged into USB 3 ports so try USB 2/1 ports instead.

- IRQ issues can occur and cause problems. An example is video hardware reserving the bus, causing needless interrupts in the system I/O path. See discussion at [FFADO IRQ Priorities How-To](https://web.archive.org/web/20231010103345/http://subversion.ffado.org/wiki/IrqPriorities). If you have a realtime or a recent kernel, you can use [rtirq](https://archlinux.org/packages/?name=rtirq) to adjust priorities of IRQ handling threads.

- Do not use the **irqbalance** daemon, or do so carefully [\[4\]](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux_for_real_time/7/html/tuning_guide/interrupt_and_process_binding).

- If you need to use multiple audio devices with JACK2, the **alsa_in** and **alsa_out** utilities can be used to have extra devices wrapped and show up as outputs in the JACK patchbay.

- Some daemons/processes can unexpectedly cause **xruns**. If you do not need it - kill it. No questions asked.

```
$ ls /var/run/daemons
$ top # or htop, ps aux, whatever you are comfortable with
$ killall -9 $processname
# systemctl stop $daemonname
```

- If you are facing a lot of *xruns* especially with [NVIDIA](NVIDIA.md), disable your GPU throttling. This can be done via the card's control applet and for NVIDIA it is "prefer maximum performance" (thanks to a post in LAU by Frank Kober[\[5\]](http://lalists.stanford.edu/lau/2009/10/0467.html)).

## Applications

Arch Linux provides the package group [pro-audio](https://archlinux.org/groups/x86_64/pro-audio/) holding all relevant (semi-) professional applications. All applications in the pro-audio package group are JACK clients. Also [lv2-plugins](https://archlinux.org/groups/x86_64/lv2-plugins/), [ladspa-plugins](https://archlinux.org/groups/x86_64/ladspa-plugins/), [dssi-plugins](https://archlinux.org/groups/x86_64/dssi-plugins/), [vst-plugins](https://archlinux.org/groups/x86_64/vst-plugins/) and [clap-plugins](https://archlinux.org/groups/x86_64/clap-plugins/) are subgroups of the pro-audio group.

> **Tip:** See [Pacman/Tips and tricks#Listing packages](https://wiki.archlinux.org/title/Pacman/Tips_and_tricks#Listing_packages) for listing members of and [Pacman#Installing package groups](https://wiki.archlinux.org/title/Pacman#Installing_package_groups) for installing package groups.

An overview and brief information on some applications is found in [List of applications/Multimedia#Audio](List_of_applications/Multimedia/audio.md). Especially the categories [Digital audio workstations](List_of_applications/Multimedia/audio/digital-audio-workstations.md), [Audio effects](List_of_applications/Multimedia/audio/audio-effects.md) and [Music trackers](List_of_applications/Multimedia/audio/music-trackers.md), as well as [Audio synthesis environments](List_of_applications/Multimedia.md) and [Sound generators](List_of_applications/Multimedia/audio/sound-generators.md) provide examples of pro audio software for recording, mixing, mastering, and sound design. Other categories include [Scorewriters](List_of_applications/Multimedia/audio/scorewriters.md), [Audio editors](List_of_applications/Multimedia/audio/audio-editors.md), [Audio converters](List_of_applications/Multimedia/audio/audio-converters.md), and [DJ](List_of_applications/Multimedia/audio/dj.md) software.

Packages not (yet) in the official repositories can be found in [proaudio](https://wiki.archlinux.org/title/Unofficial_user_repositories#proaudio). Browse the [list of packages](https://arch.osamc.de/#packages) to find the application you need or request packaging of your desired applications via [GitHub](https://github.com/osam-cologne/archlinux-proaudio).

## Hardware

The majority of sound cards and audio devices will work with no extra configuration or packages, simply set JACK to use the desired one.

This is not true for all devices, have a look at the [Category:Sound](Category/Sound.md), [/Hardware](Professional_audio/Hardware.md) as well as [Envy24control#Supported cards](Envy24control.md#supported-cards) for those special cases.

## Get help

### Mailing lists

- [Arch Linux Pro-audio](https://lists.archlinux.org/mailman3/lists/arch-proaudio.lists.archlinux.org/) Discussion about real-time multimedia, including (semi-)pro audio and video.
- [Linux Audio User](https://lists.linuxaudio.org/listinfo/linux-audio-user) The Linux pro-audio related mailing list with much traffic and a huge subscriber community of users and developers.

### IRC

- [#archlinux-proaudio](ircs://irc.libera.chat/archlinux-proaudio) - Arch Linux pro-audio channel
- [#lau](ircs://irc.libera.chat/lau) - General Linux Audio channel for users
- [#jack](ircs://irc.libera.chat/jack) - Development and support related to JACK audio system
- [#lv2](ircs://irc.libera.chat/lv2) - Development and support related to the LV2 plugin format
- [#ardour](ircs://irc.libera.chat/ardour) - Discussion and support relating to the Ardour DAW
- [#opensourcemusicians](ircs://irc.libera.chat/opensourcemusicians) - Large general OSS musician discussion channel

## See also

- [Professional audio](https://this.ven.uber.space/docs/computer/pro-audio/) Comprehensive guide for a pro-audio setup based on Arch Linux
- [lv2-plugins-aur-meta](https://aur.archlinux.org/packages/lv2-plugins-aur-meta/) (AUR) — provides many LV2 plugins
- [awesome-linuxaudio](https://github.com/nodiscc/awesome-linuxaudio) A list of software and resources for professional audio/video/live events production on the Linux platform
- [Multimedia and Games / Arch Linux Forums](https://bbs.archlinux.org/viewforum.php?id=32)
- [Realtime](https://wiki.linuxfoundation.org/realtime/start) The Linux Foundation wiki on the PREEMPT_RT patches
