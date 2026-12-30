---
title: "Speech dispatcher"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Speech_dispatcher"
license: "GFDL-1.3-or-later"
categories: ["Accessibility", "Multimedia"]
revision: 883840
updated: "2026-08-24"
---

# Speech dispatcher

**Related articles**

- [Festival](Festival.md)

Speech Dispatcher is a device independent layer for speech synthesis that provides a common easy to use interface for both client applications (programs that want to speak) and for software synthesizers (programs actually able to convert text to speech).

It is a part of the Free(b)soft project, which is intended to allow blind and visually impaired people to work with computer and Internet based on free software.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [speech-dispatcher](https://archlinux.org/packages/?name=speech-dispatcher) package. Next, install one of several supported speech synthesizers.

To use [Festival](Festival.md), install [festival-freebsoft-utils](https://aur.archlinux.org/packages/festival-freebsoft-utils/) (AUR). Follow configuration instructions in the dedicated section below.

To use a modern neural text to speech system [Piper](https://github.com/OHF-Voice/piper1-gpl), install [piper-tts](https://aur.archlinux.org/packages/piper-tts/) (AUR) and one of the voice packages for your language, e.g. [piper-voices-en-us](https://aur.archlinux.org/packages/piper-voices-en-us/) (AUR). Configure speech dispatcher to use Piper as described in the dedicated section below. Alternatively to the above AUR packages, Piper along with voices and the speech dispatcher configuration may be installed using [Pied](https://github.com/Elleo/pied), an automated graphical installer distributed via [Flatpak](Flatpak.md).

To use [eSpeak NG](https://github.com/espeak-ng/espeak-ng), install [espeakup](https://archlinux.org/packages/?name=espeakup) and [enable the service](https://wiki.archlinux.org/title/Install_Arch_Linux_with_accessibility_options#Enable_the_services). Follow configuration instructions in the section below.

## Configuration

The main configuration file is located at `/etc/speech-dispatcher/speechd.conf` however speech-dispatcher is usually run on a per user basis to allow for multiple users to have differing preferences. User configuration files are stored at `~/.config/speech-dispatcher/`. There is also support to allow different speech synthesis engine clients to have their own configurations too.

Use the included *spd-conf* tool to change configuration options. By default it will run in interactive mode and ask you a series of questions in order to generate the type of file you require. It is recommended that you create a per user configuration unless you are absolutely sure you will be the only user. Altering the system configuration requires root permissions.

### Basic configuration

To use interactive mode and answer questions about what you need run the following:

```
$ spd-conf
```

To create a per user configuration run the following:

```
$ spd-conf -uc
```

To edit the system wide configuration file run the following:

```
# spd-conf -C
```

### Festival specific

> **The factual accuracy of this article or section is disputed.** **Reason:** From testing it appears as though this step is unnecessary, as long as Festival is running as a server speech-dispatcher seems to work without this edit. (Discuss in [Talk:Speech dispatcher](https://wiki.archlinux.org/title/Talk:Speech_dispatcher))

If you intend to use [Festival](Festival.md) as your speech synthesis engine then you should also do the following:

```
$ $EDITOR ~/.config/speech-dispatcher/speechd.conf
```

Find and uncomment (by removing the `#` from in front of it) the line:

`~/.config/speech-dispatcher/speechd.conf`
```
...
#AddModule "festival"
...
```

Then save the file.

### Piper specific

> **The factual accuracy of this article or section is disputed.** **Reason:** From testing it appears that both piper-tts and pw-play do not function in the way described here, and this setup will not lead to a functional result. (Discuss in [Talk:Speech dispatcher](https://wiki.archlinux.org/title/Talk:Speech_dispatcher))

Speech dispatcher supports Piper only through a generic interface module that interacts through a custom shell command. An audio player is necessary for this. For [PipeWire](PipeWire.md), use *pw-play* from [pipewire-audio](https://archlinux.org/packages/?name=pipewire-audio); for [PulseAudio](PulseAudio.md), use *paplay*; for [ALSA](Advanced_Linux_Sound_Architecture.md), use *aplay* from [alsa-utils](https://archlinux.org/packages/?name=alsa-utils).

Test your player before putting it into the configuration file. You may get a bogus "dummy module" error or no voice output if your player doesn't work:

```
$ echo "Arch Linux is the best" | piper-tts -q -m "/usr/share/piper-voices/en/en_US/ryan/high/en_US-ryan-high.onnx" -f - | your-audio-player
```

> **Note:** `pw-play` needs a hyphen to read from stdin.

In your user's speech-dispatcher configuration file (see earlier section for how to create it), add the module and configuration file for Piper:

`~/.config/speech-dispatcher/speechd.conf`
```
AddModule "piper-tts-generic" "sd_generic" "piper-tts-generic.conf"
```

Create the following module configuration file for Piper. In the shell command, edit the path to the model for your desired voice among those in `/usr/share/piper-voices/`, and the audio player appropriate for your audio back-end:

`~/.config/speech-dispatcher/modules/piper-tts-generic.conf`
```
GenericExecuteSynth "export XDATA=\'$DATA\'; echo \"$XDATA\" | sed -z 's/\\n/ /g' | piper-tts -q -m \"/usr/share/piper-voices/en/en_US/ryan/high/en_US-ryan-high.onnx\" -s 21 -f - | your-audio-player"

AddVoice "en-US" "MALE1"   "en_US-ryan-high"
```

The shell command needs to filter out the newlines, since `piper-tts` exits on newline. To accomplish this, the input text, which speech-dispatcher substitutes into the shell command as a literal string in place of the `$DATA` placeholder string, is first assigned to an environment variable, the contents of the variable is then piped into `sed` for substitution of the newline character with a space.

A multi-voice setup can be realized utilizing the `$VOICE` variable. The following example assumes the appropriate `.onnx` and `.onnx.json` files are placed in a flat directory:

`~/.config/speech-dispatcher/modules/piper-tts-generic.conf`
```
GenericExecuteSynth "echo \'$DATA\' | piper-tts --model /path/to/piper-tts-voices/$VOICE -f - | your-audio-player"

AddVoice "de-DE" "male1" "de_DE-thorsten-high.onnx"

AddVoice "en-US" "female1" "en_US-lessac-low.onnx"
AddVoice "en-US" "male1" "en_US-ryan-medium.onnx"

DefaultVoice "en_US-lessac-low.onnx"
```

`$VOICE` is equal to the third argument provided to `AddVoice` - considered "name" of the voice - and must match the `.onnx` filename. If a client does not explicitly specify a voice then `$VOICE` equals `no_voice`. Set `DefaultVoice` as a fallback to catch that situation.

### Socket activation

Speech Dispatcher from version [0.12.0](https://github.com/brailcom/speechd/releases/tag/0.12.0) onwards allows activation via socket. This feature allows Flatpak applications such as Foliate, for example, to use the text-to-speech feature using Speech Dispatcher. To initialize the socket, [start](Help/Reading.md#control-of-systemd-units) the `speech-dispatcher.socket` [user unit](Systemd/User.md), which you can also [enable](Help/Reading.md#control-of-systemd-units) so that the socket is always available at system startup.

## Usage

Using speech-dispatcher directly is not a common scenario as its intended to provide an access layer to other speech synthesis engines, that said you can interact with it directly by using the included *spd-say* binary as follows:

```
$ spd-say "Arch Linux is the best"
```

The Firefox browser is one of the applications that supports speech-dispatcher. Switch to reader view (`Ctrl+Alt+R`) and a button for narration (headphones icon) should be visible in the small menu. You may need to restart Firefox whenever speech-dispatcher daemon is started or restarted.

The Okular PDF viewer also supports speech-dispatcher. Select text in *Text Selection* mode, right-click it, and choose *Speak Text*, or choose *Speak Current Page* in the Tools menu. You may need to restart Okular whenever speech-dispatcher daemon is started or restarted.

## Troubleshooting

### Logs

Speech-dispatcher writes very little to the system journal, however it does write useful information to its own logs. You can find the location of these in the output of this command:

```
$ /usr/bin/speech-dispatcher -l 3
```

### Spd-conf tests

`spd-conf` contains a routine to test the operation of speech-dispatcher, you can run it with the following command:

```
$ spd-conf -d
```

Or use the following to get a very verbose log dump:

```
$ spd-conf -D
```

Other tests are available, for example testing [ALSA](Advanced_Linux_Sound_Architecture.md), [PulseAudio](PulseAudio.md) and [Festival](Festival.md), to see a full list of available options run the following:

```
$ spd-conf --help
```

Most of the available tests will run as part of the test routine.

### Speech-dispatcher fails to start

The tests above won't work if speech-dispatcher fails to start. If you want more information than is in the logs you can attempt to start the server like this:

```
$ /usr/bin/speech-dispatcher -l 3
```

This will output information about the startup process to the terminal.

### Using TTS causes the dummy output module to speak an error message

> **This article or section needs expansion.** **Reason:** Its probably possible to automate this using a systemd service file (Discuss in [Talk:Speech dispatcher](https://wiki.archlinux.org/title/Talk:Speech_dispatcher))

This happens when speech dispatcher cannot connect to the speech synthesis engine. If you are using [Festival](Festival.md) then it needs to be running as a server, this can be achieved with the following command:

```
$ festival --server &
```

## See also

- [Online project documentation](https://htmlpreview.github.io/?https://github.com/brailcom/speechd/blob/master/doc/speech-dispatcher.html#toc-User_0027s-Documentation-1)
- Project Homepage - <https://freebsoft.org/speechd>
- Project Github page - <https://github.com/brailcom/speechd>
- Project documentation page (html source code) - <https://github.com/brailcom/speechd/blob/master/doc/speech-dispatcher.html>
