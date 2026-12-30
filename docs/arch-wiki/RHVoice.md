---
title: "RHVoice"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/RHVoice"
license: "GFDL-1.3-or-later"
categories: ["Accessibility", "Multimedia"]
revision: 831840
updated: "2025-04-12"
---

# RHVoice

**Related articles**

- [List of applications/Other#Speech synthesizers](List_of_applications/Other/accessibility.md#speech-synthesizers)

[RHVoice](https://github.com/RHVoice/RHVoice) is a multilingual speech synthesizer. It uses [statistical parametric synthesis](https://en.wikipedia.org/wiki/Speech_synthesis#HMM-based_synthesis) and relies on existing open-source speech technologies (mainly [HTS](https://hts.sp.nitech.ac.jp/) and related software).

## Installation

[Install](Help/Reading.md#installation-of-packages) the [rhvoice](https://archlinux.org/packages/?name=rhvoice) package. Also install necessary [#Languages](RHVoice.md#languages) and [#Voices](RHVoice.md#voices).

## Languages

Initially, RHVoice could speak only Russian. But now it supports many other languages.

Available languages list you can get by command:

```
$ pacman -Ss rhvoice-lang
```

| Package name | Language |
|---|---|
| [rhvoice-language-albanian](https://archlinux.org/packages/?name=rhvoice-language-albanian) | Albanian |
| [rhvoice-language-brazilian-portuguese](https://archlinux.org/packages/?name=rhvoice-language-brazilian-portuguese) | Portuguese |
| [rhvoice-language-english](https://archlinux.org/packages/?name=rhvoice-language-english) | English |
| [rhvoice-language-esperanto](https://archlinux.org/packages/?name=rhvoice-language-esperanto) | Esperanto |
| [rhvoice-language-georgian](https://archlinux.org/packages/?name=rhvoice-language-georgian) | Georgian |
| [rhvoice-language-kyrgyz](https://archlinux.org/packages/?name=rhvoice-language-kyrgyz) | Kyrgyz |
| [rhvoice-language-macedonian](https://archlinux.org/packages/?name=rhvoice-language-macedonian) | Macedonian |
| [rhvoice-language-polish](https://archlinux.org/packages/?name=rhvoice-language-polish) | Polish |
| [rhvoice-language-russian](https://archlinux.org/packages/?name=rhvoice-language-russian) | Russian |
| [rhvoice-language-tatar](https://archlinux.org/packages/?name=rhvoice-language-tatar) | Tatar |
| [rhvoice-language-ukrainian](https://archlinux.org/packages/?name=rhvoice-language-ukrainian) | Ukrainian |

## Voices

Voices are built from recordings of natural speech. They have small footprints, because only statistical models are stored on users' computers. And though the voices lack the naturalness of the synthesizers which generate speech by combining segments of the recordings themselves, they are still very intelligible and resemble the speakers who recorded the source material.

Available voices list you can get by command:

```
$ pacman -Ss rhvoice-voice
```

| Package name | Language | Note |
|---|---|---|
| [rhvoice-voice-hana](https://archlinux.org/packages/?name=rhvoice-voice-hana) | Albanian |  |
| [rhvoice-voice-leticia-f123](https://archlinux.org/packages/?name=rhvoice-voice-leticia-f123) | Portuguese |  |
| [rhvoice-voice-alan](https://archlinux.org/packages/?name=rhvoice-voice-alan) | English | Scottish English |
| [rhvoice-voice-bdl](https://archlinux.org/packages/?name=rhvoice-voice-bdl) | English |  |
| [rhvoice-voice-clb](https://archlinux.org/packages/?name=rhvoice-voice-clb) | English |  |
| [rhvoice-voice-evgeniy-eng](https://archlinux.org/packages/?name=rhvoice-voice-evgeniy-eng) | English | Evgeniy Chebatkov (StandUp comedian, voice actor) |
| [rhvoice-voice-lyubov](https://archlinux.org/packages/?name=rhvoice-voice-lyubov) | English | Lyubov Sablina (teacher at the language center "Lingua Belle") |
| [rhvoice-voice-slt](https://archlinux.org/packages/?name=rhvoice-voice-slt) | English |  |
| [rhvoice-voice-spomenka](https://archlinux.org/packages/?name=rhvoice-voice-spomenka) | Esperanto |  |
| [rhvoice-voice-natia](https://archlinux.org/packages/?name=rhvoice-voice-natia) | Georgian |  |
| [rhvoice-voice-azamat](https://archlinux.org/packages/?name=rhvoice-voice-azamat) | Kyrgyz |  |
| [rhvoice-voice-nazgul](https://archlinux.org/packages/?name=rhvoice-voice-nazgul) | Kyrgyz |  |
| [rhvoice-voice-kiko](https://archlinux.org/packages/?name=rhvoice-voice-kiko) | Macedonian | Developed by [LouderPages](https://louderpages.org/kiko) |
| [rhvoice-voice-suze](https://archlinux.org/packages/?name=rhvoice-voice-suze) | Macedonian | Developed by [Branislav Gerazov](https://github.com/gerazov) |
| [rhvoice-voice-magda](https://archlinux.org/packages/?name=rhvoice-voice-magda) | Polish |  |
| [rhvoice-voice-natan](https://archlinux.org/packages/?name=rhvoice-voice-natan) | Polish |  |
| [rhvoice-voice-aleksandr](https://archlinux.org/packages/?name=rhvoice-voice-aleksandr) | Russian | Aleksandr Karlov (TV and radio host, audiobook reader).<br>The current version of the HQ voice has a higher quality than the previous version, their sound is different, so the new version is temporarily separated into a separate voice to collect feedback. This version may contain issues that are not present in the original voice. Since the speech base is open, [we will be happy](https://rhvoice.su) for your participation in improving the voice. |
| [rhvoice-voice-aleksandr-hq](https://archlinux.org/packages/?name=rhvoice-voice-aleksandr-hq) | Russian | Aleksandr Karlov (TV and radio host, audiobook reader).<br>The current version of the HQ voice has a higher quality than the previous version, their sound is different, so the new version is temporarily separated into a separate voice to collect feedback. This version may contain issues that are not present in the original voice. Since the speech base is open, [we will be happy](https://rhvoice.su) for your participation in improving the voice. |
| [rhvoice-voice-anna](https://archlinux.org/packages/?name=rhvoice-voice-anna) | Russian |  |
| [rhvoice-voice-arina](https://archlinux.org/packages/?name=rhvoice-voice-arina) | Russian | Arina Syukkya (event organizer, designer) |
| [rhvoice-voice-artemiy](https://archlinux.org/packages/?name=rhvoice-voice-artemiy) | Russian | Artemiy Lebedev (designer, blogger, traveler) |
| [rhvoice-voice-elena](https://archlinux.org/packages/?name=rhvoice-voice-elena) | Russian |  |
| [rhvoice-voice-evgeniy-rus](https://archlinux.org/packages/?name=rhvoice-voice-evgeniy-rus) | Russian | Evgeniy Chebatkov (StandUp comedian, voice actor) |
| [rhvoice-voice-irina](https://archlinux.org/packages/?name=rhvoice-voice-irina) | Russian |  |
| [rhvoice-voice-mikhail](https://archlinux.org/packages/?name=rhvoice-voice-mikhail) | Russian | Mikhail Sokolov (news anchor on Autoradio) |
| [rhvoice-voice-pavel](https://archlinux.org/packages/?name=rhvoice-voice-pavel) | Russian | Pavel Klyachenko (psychologist, tiflopsychologist) |
| [rhvoice-voice-tatiana](https://archlinux.org/packages/?name=rhvoice-voice-tatiana) | Russian | Tatiana Kruk (host of broadcasts on «[Tiflo Info](https://tiflo.info/)») |
| [rhvoice-voice-victoria](https://archlinux.org/packages/?name=rhvoice-voice-victoria) | Russian | Natalya Arsenyeva (radio host and author of the travel blog "I was there") |
| [rhvoice-voice-vitaliy](https://archlinux.org/packages/?name=rhvoice-voice-vitaliy) | Russian | Vitaliy Chuvaev (brand voice of Russia Today TV channel) |
| [rhvoice-voice-yuriy](https://archlinux.org/packages/?name=rhvoice-voice-yuriy) | Russian | Yuriy Zaborovsky (Soviet and Russian actor, audiobook reader) |
| [rhvoice-voice-talgat](https://archlinux.org/packages/?name=rhvoice-voice-talgat) | Tatar |  |
| [rhvoice-voice-anatol](https://archlinux.org/packages/?name=rhvoice-voice-anatol) | Ukrainian |  |
| [rhvoice-voice-marianna](https://archlinux.org/packages/?name=rhvoice-voice-marianna) | Ukrainian | Marianna Firtka (radio presenter) |
| [rhvoice-voice-natalia](https://archlinux.org/packages/?name=rhvoice-voice-natalia) | Ukrainian |  |
| [rhvoice-voice-volodymyr](https://archlinux.org/packages/?name=rhvoice-voice-volodymyr) | Ukrainian | Volodymyr Beglov (journalist, radio host, lecturer) |

### Synthesis example

You can listen to examples of speech synthesis for different voices [here](https://rhvoice.su/voices/) and [here](https://data2data.ru/tts/).

## Configuration

Configuration file located at: `/etc/RHVoice/RHVoice.conf`.

File format and available settings are detail described in [official documentation](https://github.com/RHVoice/RHVoice/blob/master/doc/en/Configuration-file.md).

### Speech-dispatcher

RHVoice includes module for [speech-dispatcher](https://archlinux.org/packages/?name=speech-dispatcher).

Everything should work out of the box without additional settings. But if you want to set RHVoice as the default synthesizer for speech-dispatcher, use the `spd-conf` utility or change the configuration file manually (if you want to change per-user configuration, edit `~/.config/speech-dispatcher/speechd.conf` instead):

`/etc/speech-dispatcher/speechd.conf`
```
# -----OUTPUT MODULES CONFIGURATION-----
...
DefaultModule rhvoice
...
```

## Usage

If configuration you made is correct, the following commands will allow you to start the synthesis (for voice `bdl`):

```
$ echo "test" | RHVoice-test -p "bdl"
$ spd-say -o rhvoice -y bdl "test"
```

## Dictionaries

User dictionaries must be created in the `/etc/RHVoice/dicts/` directory, for example, for the English language: `/etc/RHVoice/dicts/English/`.

## See also

- RHVoice [home page](https://rhvoice.org).
- Project [RHVoice](https://github.com/RHVoice) in GitHub.
- [Official documentation](https://github.com/RHVoice/RHVoice/blob/master/doc/en/index.md).
- [RHVoice Lab](https://rhvoice.su/) - Lab for creating new voices
