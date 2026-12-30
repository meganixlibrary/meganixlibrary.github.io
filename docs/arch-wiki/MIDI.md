---
title: "MIDI"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/MIDI"
license: "GFDL-1.3-or-later"
categories: ["Music"]
revision: 869267
updated: "2026-03-16"
---

# MIDI

**Related articles**

- [USB MIDI keyboards](USB_MIDI_keyboards.md)

[MIDI](https://en.wikipedia.org/wiki/MIDI) itself, which stands for "Musical Instrument Digital Interface", is just a protocol and standard for communication between musical instruments and any device that understands the language. It can be used to control an array of synthesizers, make a tin can sound like a drum, or even operate industrial equipments.

The scope of this article, however, will mainly focus on the usage of MIDI in computer systems for playback of files that contain MIDI data. These files usually come with the `.mid` extension, and were hugely popular in the golden days of multimedia computing to share music. In professional music composition/arrangement, it still plays a vital role.

## MIDI file

Without going into the details of what the format is composed of, you just need to understand that a MIDI file eg. `foobar.mid` does not contain any digital audio data, hence no "PCM stream". It is a common misconception that MIDI is a sound file format, and as such you usually see people complaining that music player applications cannot play the file. Here is a very beginner-friendly outline of what a MIDI/MID file contains:

```
# FOOBAR.MID
Note ON
  Use Instrument #1
  Play Note C1
  Set Volume at 100
  Set Pitch at 50
```

In order for such a file to be useful, there needs to be an "engine" that can translate the data to music. This engine will have a "tone generator", and this is what we call a "synthesizer". So any player that can play back a MIDI file without MIDI-capable hardware (your computer's sound device), has a synthesizer built-in or uses an external one. A typical keyboard (not the thing you are typing on) is actually made up of two components - a MIDI "controller" (the keys) and a synthesizer (tone generator/module; the thing that makes sound).

So up to this point, you should be able to understand that:

- There needs to be a synthesizer to play a MIDI file.
- A synthesizer can be hardware or software.
- Most computer soundcards/chipsets do NOT have synthesizers.
- You need a synthesizer with a proper "sound bank" (collection of sounds) to be able to enjoy all the glory of MIDI files.
- If a certain instrument is not in the sound bank, your synthesizer will not play anything for notes using that instrument.
- If a certain instrument in the file corresponds to a different one in the sound bank, your synthesizer will play a different sound (obviously).

## General MIDI sound bank

[General MIDI](https://en.wikipedia.org/wiki/General_MIDI) (GM) is a specification to standardise numerous MIDI-related matters, particularly that of instruments layout in a collection of sounds. A "soundbank" which is GM-compatible means that it meets the criteria of General MIDI, and as long as the MIDI file is also GM-compatible (as in nothing extraordinary is defined - such as introducing a new instrument or having one in a different location of the sound bank), the playback will be as intended since the sound bank has the correct instrument/handler for the MIDI message/event. One of the most popular sound bank format is [SoundFont](https://en.wikipedia.org/wiki/SoundFont), particularly SF2. Another popular format is [Gravis UltraSound](https://en.wikipedia.org/wiki/Gravis_UltraSound) (GUS) patch files.

- If you have a soundcard which can make use of soundfonts, you can load a *.sf2* file onto it.
- If you do not have a soundcard which can make use of soundfonts (basically no hardware synthesizer), you can use a software synthesizer and load the SF2 file. In turn, you can find some way to globally make use of this synthesizer.

### List of SoundFonts

- **FatBoy** — A free GM/GS SoundFont for classic video game MIDI, emulation, and general usage.
  <https://web.archive.org/web/20220124174052/https://fatboy.site/> || [soundfont-fatboy](https://aur.archlinux.org/packages/soundfont-fatboy/) (AUR)

- **Fluid** — Frank Wen's pro-quality GM/GS soundfont.
  <https://web.archive.org/web/20020804030405/http://www.jazzybee.com/fluid/> || [soundfont-fluid](https://archlinux.org/packages/?name=soundfont-fluid)

- **FreePats** — Free and open general MIDI sound set.
  <https://web.archive.org/web/20240925205657/https://freepats.zenvoid.org/SoundSets/general-midi.html> || [freepats-general-midi](https://archlinux.org/packages/?name=freepats-general-midi)

- **GeneralUser GS** — A GM and GS compatible SoundFont bank made by S. Christian Collins for composing, playing MIDI files, and retro gaming.
  <https://www.schristiancollins.com/generaluser.php> || [soundfont-generaluser](https://aur.archlinux.org/packages/soundfont-generaluser/) (AUR)

There are a number of additional SoundFonts in the AUR: [search for soundfont-](https://aur.archlinux.org/packages?K=soundfont-). See also the [FluidSynth Wiki](https://github.com/FluidSynth/fluidsynth/wiki/SoundFont).

## Hardware playback

> **This article or section needs expansion.** **Reason:** More details on soundcards and MIDI, possibly links to SBLive MIDI here... (Discuss in [Talk:MIDI](https://wiki.archlinux.org/title/Talk:MIDI))

If you simply need to play a MIDI file on a MIDI-capable hardware device (e.g. a hardware synthesizer), you can use the `aplaymidi` command from [alsa-utils](https://archlinux.org/packages/?name=alsa-utils).

To get the list of the available MIDI ports, use the command

```
$ aplaymidi -l
```

Then to play a MIDI file, specify it along with an available port of the preferred MIDI device that you got from the output of the previous command. For example like this:

```
$ aplaymidi -p 24:0 midi_file.mid
```

### SB Audigy 1 - Emu10k1 WaveTable

First, make sure that the *Synth* mixer control is not muted and that *Audigy Analog/Digital output Jack* is set to *\[Off\]*.

To check and adjust them, use *alsamixer* or your mixer of choice.

Next, build and install the [awesfx](https://aur.archlinux.org/packages/awesfx/) (AUR) package from the [AUR](https://wiki.archlinux.org/title/Arch_User_Repository). Then, load a SoundFont file on the Emux WaveTable, like so:

```
$ asfxload /path/to/any/file.sf2
```

The *.sf2* file can be any SoundFont. If you have access to *2GMGSMT.SF2* on Windows, you can use that one.

You should be all set now. To play your *.mid* files with `aplaymidi`, you will have to do as follows:

Get a list of the available MIDI ports by running

`$ aplaymidi -l`
```
Port    Client name                      Port name
14:0    Midi Through                     Midi Through Port-0
28:0    SB Live! 5.1 [SB0060]            EMU10K1 MPU-401 (UART)
29:0    Emu10k1 WaveTable                Emu10k1 Port 0
29:1    Emu10k1 WaveTable                Emu10k1 Port 1
29:2    Emu10k1 WaveTable                Emu10k1 Port 2
29:3    Emu10k1 WaveTable                Emu10k1 Port 3
```

Then, pick an available "Emu10k1 WaveTable" MIDI port, in this case 29:0, and specify it as such:

```
$ aplaymidi -p 29:0 midi_file.mid
```

## Software playback

"Why can I play MIDI with Windows Media Player, then?"

Well, because Windows has a default software synthesizer which acts globally. Even then, it lacks the quality which should be expected of modern computers. If there were a way to do it on Linux, you would be able to play back MIDI from any player too. Perhaps a MIDI server (which will hold a synthesizer of choice) that sits within the sound server, like Phonon or PulseAudio. Nevertheless, nothing of this sort has been implemented and you can only play MIDI with a player, or sound server, that has a plug-in to source a synthesizer, or has a synthesizer itself.

### Synthesizers

#### FluidSynth

MIDI player and a daemon adding MIDI support to ALSA. It supports SoundFonts only. See [FluidSynth](FluidSynth.md).

#### TiMidity++

MIDI to WAVE converter and player. It supports both SoundFonts and Gravis UltraSound patch files. See [Timidity++](Timidity++.md).

#### WildMIDI

[WildMIDI](https://github.com/Mindwerks/wildmidi) is a simple software MIDI player. It uses Gravis UltraSound patch files to convert MIDI files into audio. SoundFonts are not supported yet.[\[1\]](https://github.com/Mindwerks/wildmidi/issues/8) In order to use it, a configuration file [wildmidi.cfg(5)](https://man.archlinux.org/man/wildmidi.cfg.5) is needed which points to the GUS patches:

`/etc/wildmidi/wildmidi.cfg`
```
dir /path/to/any
source /path/to/any/timidity.cfg
```

The configuration file format is mostly compatible with TiMidity++.

You can simply use WildMIDI to play MIDI files:

```
$ wildmidi example.mid
```

To convert MIDI files to WAV format:

```
$ wildmidi example.mid -o example.wav
```

See [wildmidi(1)](https://man.archlinux.org/man/wildmidi.1) for more options.

### Players

#### GStreamer-based players

MIDI files can be played in GNOME Videos and all other players using [GStreamer](GStreamer.md) as backend after having installed [gst-plugins-bad](https://archlinux.org/packages/?name=gst-plugins-bad) and a SoundFont ([soundfont-fluid](https://archlinux.org/packages/?name=soundfont-fluid) for example). It uses [FluidSynth](FluidSynth.md) as synthesizer and picks up the first usable SoundFont from the `/usr/share/soundfonts/` directory.

#### VLC

The FluidSynth plugin provides MIDI playback support for [VLC](VLC_media_player.md) using [FluidSynth](FluidSynth.md) as synthesizer. A SoundFont needs to be installed, and VLC will detect it automatically. If multiple SoundFonts are installed, you can choose one in VLC preferences (*Tools > Preferences*): you have to show all settings. Then, go to *Input/Codecs > Audio codecs > FluidSynth*.

And, if you installed e.g. Fluid, set the location to `/usr/share/soundfonts/FluidR3_GM.sf2`.

#### Audacious

The AMIDI-Plug from the [audacious-plugins](https://archlinux.org/packages/?name=audacious-plugins) package provides MIDI playback support for [Audacious](Audacious.md) using [FluidSynth](FluidSynth.md) as synthesizer. You can specify the SoundFont to use for playback in the settings of its MIDI output plugin (*File > Preferences > Plugins > Input > AMIDI-Plug > Preferences*).

#### DeaDBeeF

[deadbeef](https://aur.archlinux.org/packages/deadbeef/) (AUR) player is able to play MIDI files via its WildMidi player plugin. It does not support SoundFonts, just Gravis UltraSound patch files. You can specify the configuration file location in DeaDBeeF by going to *Edit > Preferences > Plugins > WildMidi Player > Configure*.

#### Drumstick

Drumstick MIDI File Player is able to play MIDI files using [FluidSynth](FluidSynth.md) as synthesizer. Install [dmidiplayer](https://aur.archlinux.org/packages/dmidiplayer/) (AUR).
