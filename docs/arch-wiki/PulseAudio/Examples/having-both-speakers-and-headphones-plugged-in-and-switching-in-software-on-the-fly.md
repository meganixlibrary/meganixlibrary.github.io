---
title: "PulseAudio/Examples: Having both speakers and headphones plugged in and switching in software on-the-fly"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PulseAudio/Examples#Having_both_speakers_and_headphones_plugged_in_and_switching_in_software_on-the-fly"
license: "GFDL-1.3-or-later"
categories: ["Sound"]
revision: 858325
updated: "2025-12-21"
part_of: "PulseAudio/Examples.md"
---

# PulseAudio/Examples: Having both speakers and headphones plugged in and switching in software on-the-fly

> **This article or section is out of date.** **Reason:** The instructions need to be updated for latest PulseAudio. (Discuss in [Talk:PulseAudio/Examples#Having both speakers and headphones plugged in and switching in software on-the-fly](https://wiki.archlinux.org/title/Talk:PulseAudio/Examples#Having_both_speakers_and_headphones_plugged_in_and_switching_in_software_on-the-fly))

By design, PulseAudio automatically turns off Line Out when headphones are plugged in and uses Headphone slider instead. You can observe this behavior in [alsamixer(1)](https://man.archlinux.org/man/alsamixer.1). What we want is to have Headphone and Line Out sliders working separately and at the same time. This is extremely useful if you want to remap Realtek's jacks to have, say, Rear Green for headphones and Blue for speakers (with the help of [hdajackretask](../../Advanced_Linux_Sound_Architecture.md#reconfiguring-inputoutput-ports) from [alsa-tools](https://archlinux.org/packages/?name=alsa-tools)).

To achieve this, you should directly edit PulseAudio mixer configuration.

1\. We tell PulseAudio that headphones are always plugged in.

Edit: `/usr/share/pulseaudio/alsa-mixer/paths/analog-output-lineout.conf`.

Find:

```
[Jack Headphone]
state.plugged = no
state.unplugged = unknown
```

Change `no` to `yes`.

2\. By default, Line Out's volume controlled only by Master, and not by Line Out slider itself. We want to merge Line Out with Master.

Add this snippet to the end of the file:

```
[Element Line Out]
switch = mute
volume = merge
```

3\. We need to completely cut off Line Out when we use headphones.

Edit: `/usr/share/pulseaudio/alsa-mixer/paths/analog-output-headphones.conf`.

Add this snippet to the end of the file:

```
[Element Line Out]
switch = off
volume = off
```

> **Note:** On some systems you might need to use `[Element Front]` instead of `[Element Line Out]`.

4\. Like PulseAudio, ALSA itself cuts off speakers when headphones are plugged in. Run `alsamixer` (in case of Realtek HDA `alsamixer -c0`) and change `Auto-Mute mode` to `disabled`.

5\. Restart PulseAudio:

```
$ pulseaudio -k
$ pulseaudio --start
```

Now you have two separate ports on the same sink in PulseAudio. They mute each other, so you can switch to headphones and this will mute Line Out, and vice versa. To switch between ports you can use [GNOME](../../GNOME.md) or [Plasma](../../KDE/installation.md#plasma) sound mixer, or install appropriate desktop extension.
