---
title: "PulseAudio: Installation"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PulseAudio#Installation"
license: "GFDL-1.3-or-later"
categories: ["Sound"]
revision: 861028
updated: "2026-01-13"
part_of: "PulseAudio.md"
---

# PulseAudio: Installation

[Install](../Help/Reading.md#installation-of-packages) the [pulseaudio](https://archlinux.org/packages/?name=pulseaudio) package.

Some PulseAudio modules are not included in the main package and must be installed separately if needed:

- [pulseaudio-alsa](https://archlinux.org/packages/?name=pulseaudio-alsa) for PulseAudio to manage ALSA as well, see [#ALSA](back-end-configuration.md#alsa)
- [pulseaudio-bluetooth](https://archlinux.org/packages/?name=pulseaudio-bluetooth) for [Bluetooth](../Bluetooth.md) support (BlueZ), see the [Bluetooth headset](../Bluetooth_headset.md) page
- [pulseaudio-equalizer](https://archlinux.org/packages/?name=pulseaudio-equalizer) for equalizer sink (*qpaeq*)
- [pulseaudio-jack](https://archlinux.org/packages/?name=pulseaudio-jack) for [JACK](../JACK_Audio_Connection_Kit.md) sink, source and jackdbus detection
- [pulseaudio-lirc](https://archlinux.org/packages/?name=pulseaudio-lirc) for infrared volume control with [LIRC](../LIRC.md)
- [pulseaudio-zeroconf](https://archlinux.org/packages/?name=pulseaudio-zeroconf) for Zeroconf ([Avahi](../Avahi.md)/DNS-SD) support

## Front-ends

There are a number of front-ends available for controlling the PulseAudio daemon:

### Console

- **ncpamixer** — Ncurses mixer for PulseAudio inspired by *pavucontrol*.
  <https://github.com/fulhax/ncpamixer> || [ncpamixer](https://aur.archlinux.org/packages/ncpamixer/) (AUR)

- **pacmixer** — [alsamixer(1)](https://man.archlinux.org/man/alsamixer.1) alike for PulseAudio.
  <https://github.com/KenjiTakahashi/pacmixer> || [pacmixer](https://aur.archlinux.org/packages/pacmixer/) (AUR)

- **PAmix** — Ncurses PulseAudio mixer similar to *pavucontrol*.
  <https://github.com/patroclos/PAmix> || [pamix](https://aur.archlinux.org/packages/pamix/) (AUR)

- **pamixer** — PulseAudio command line mixer.
  <https://github.com/cdemoulins/pamixer> || [pamixer](https://archlinux.org/packages/?name=pamixer)

- **pavolume** — Simple command-line volume control for PulseAudio with libnotify messages.
  <https://github.com/sseemayer/pavolume> || [pavolume-git](https://aur.archlinux.org/packages/pavolume-git/) (AUR)

- **Ponymix** — Command line mixer for PulseAudio.
  <https://github.com/falconindy/ponymix> || [ponymix](https://aur.archlinux.org/packages/ponymix/) (AUR)

- **pulseaudio-ctl** — Control PulseAudio volume from the shell or mapped to keyboard shortcuts.
  <https://github.com/graysky2/pulseaudio-ctl> || [pulseaudio-ctl](https://aur.archlinux.org/packages/pulseaudio-ctl/) (AUR)

- **pulsemixer** — CLI and curses mixer for PulseAudio. Discontinued development.
  <https://github.com/GeorgeFilipkin/pulsemixer> || [pulsemixer](https://archlinux.org/packages/?name=pulsemixer)

### Graphical

- **KMix** — [KDE](../KDE.md) volume control application supporting several platforms including PulseAudio, system tray applet configurable.
  <https://apps.kde.org/kmix/> || [kmix](https://archlinux.org/packages/?name=kmix)

- **MicTray** — Lightweight system tray application which lets you control the microphone state and volume using PulseAudio.
  <https://github.com/Junker/MicTray> || [mictray](https://aur.archlinux.org/packages/mictray/) (AUR)

- **pa-applet** — System tray applet for PulseAudio with volume bar.
  <https://github.com/fernandotcl/pa-applet> || [pa-applet-git](https://aur.archlinux.org/packages/pa-applet-git/) (AUR)

- **pa-notify** — PulseAudio or PipeWire volume notification daemon.
  <https://github.com/ikrivosheev/pa-notify> || [pa-notify](https://aur.archlinux.org/packages/pa-notify/) (AUR)

- **pasystray** — System tray applet for PulseAudio.
  <https://github.com/christophgysin/pasystray> || [pasystray](https://archlinux.org/packages/?name=pasystray)

- **plasma-pa** — [KDE](../KDE.md) Plasma applet for audio volume management using PulseAudio.
  <https://invent.kde.org/plasma/plasma-pa> || [plasma-pa](https://archlinux.org/packages/?name=plasma-pa)

- **PulseAudio Equalizer** — LADSPA based multiband equalizer for PulseAudio.
  <https://github.com/pulseaudio-equalizer-ladspa/equalizer> || [pulseaudio-equalizer-ladspa](https://archlinux.org/packages/?name=pulseaudio-equalizer-ladspa)

- **PulseAudio Graph Control** — Electron-based volume and graph control for PulseAudio.
  <https://github.com/futpib/pagraphcontrol#readme> || [pagraphcontrol-git](https://aur.archlinux.org/packages/pagraphcontrol-git/) (AUR)

- **PulseAudio Preferences** — Simple GTK configuration dialog for PulseAudio.
  <https://freedesktop.org/software/pulseaudio/paprefs/> || [paprefs](https://archlinux.org/packages/?name=paprefs)

- **PulseAudio Volume Control** — Simple GTK volume control tool ("mixer") for PulseAudio.
  <https://freedesktop.org/software/pulseaudio/pavucontrol/> || [pavucontrol](https://archlinux.org/packages/?name=pavucontrol)

- **PulseAudio Volume Control (Qt)** — Mixer for PulseAudio (Qt port of *pavucontrol*).
  <https://github.com/lxqt/pavucontrol-qt> || [pavucontrol-qt](https://archlinux.org/packages/?name=pavucontrol-qt)

- **PulseAudio Volume Meter** — Simple GTK volume meter for PulseAudio. Discontinued development.
  <http://0pointer.de/lennart/projects/pavumeter/> || [pavumeter](https://aur.archlinux.org/packages/pavumeter/) (AUR)

- **PulseEffects** — Audio effects for PulseAudio applications.
  <https://github.com/wwmm/easyeffects/tree/pulseaudio-legacy> || [pulseeffects-legacy](https://aur.archlinux.org/packages/pulseeffects-legacy/) (AUR)

- **Volctl** — Per-application system tray applet volume control and OSD for PulseAudio.
  <https://buzz.github.io/volctl/> || [volctl](https://aur.archlinux.org/packages/volctl/) (AUR)

- **Xfce PulseAudio Panel Plugin** — PulseAudio plugin for [Xfce](../Xfce.md)4 panel.
  <https://goodies.xfce.org/projects/panel-plugins/xfce4-pulseaudio-plugin> || [xfce4-pulseaudio-plugin](https://archlinux.org/packages/?name=xfce4-pulseaudio-plugin)
