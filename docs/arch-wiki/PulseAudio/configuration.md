---
title: "PulseAudio: Configuration"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PulseAudio#Configuration"
license: "GFDL-1.3-or-later"
categories: ["Sound"]
revision: 861028
updated: "2026-01-13"
part_of: "PulseAudio.md"
---

# PulseAudio: Configuration

By default, PulseAudio is configured to automatically detect all sound cards and manage them. It takes control of all detected ALSA devices and redirects all audio streams to itself, making the PulseAudio daemon the central configuration point. The daemon should work mostly out of the box, only requiring a few minor tweaks.

While PulseAudio usually runs fine out of the box and requires only minimal configuration, advanced users can change almost every aspect of the daemon by either altering the default configuration file to disable modules or writing your own from scratch.

PulseAudio runs as a server daemon that can run either system-wide or on per-user basis using a client/server architecture. The daemon by itself does nothing without its **modules** except to provide an API and host dynamically loaded modules. The audio routing and processing tasks are all handled by various modules, including PulseAudio's native protocol itself (provided by [module-native-protocol-unix](https://www.freedesktop.org/wiki/Software/PulseAudio/Documentation/User/Modules/#module-native-protocol-unixtcp)). Clients reach the server through one of many protocol modules that will accept audio from external sources, route it through PulseAudio and eventually have it go out through a final other module. The output module does not have to be an actual sound output: it can dump the stream into a file, stream it to a broadcasting server such as [Icecast](../Icecast.md), or even just discard it.

You can find a detailed list of all available modules at [PulseAudio Loadable Modules](https://www.freedesktop.org/wiki/Software/PulseAudio/Documentation/User/Modules/). To enable them you can just add a line `load-module module-name-from-list` to `~/.config/pulse/default.pa`.

## Configuration files

PulseAudio will first look for configuration files in the home directory `~/.config/pulse/`, and if they are not found, the system-wide configuration from `/etc/pulse/` will be applied.

> **Tip:**
> - It is strongly suggested not to edit system-wide configuration files, but rather edit user ones. Create the `~/.config/pulse` directory, then copy the system configuration files into it and edit according to your need.
> - Make sure you keep user configuration in sync with changes to the packaged files in `/etc/pulse/`. Otherwise, PulseAudio may refuse to start due to configuration errors.
> - There is usually no need to add your user to the `audio` group, as PulseAudio uses [udev](../Udev.md) and *logind* to give access dynamically to the currently "active" user. Exceptions would include running the machine headless so that there is no currently "active" user.

### daemon.conf

This is the main configuration file to configure the daemon itself. It defines base settings like the default sample rates used by modules, resampling methods, realtime scheduling and various other settings related to the server process. These can not be changed at runtime without restarting the PulseAudio daemon. The defaults are sensible for most users, see the [pulse-daemon.conf(5)](https://man.archlinux.org/man/pulse-daemon.conf.5) [man page](../Man_page.md) for additional information. Boolean options accepts any of these: `true`, `yes`, `on` and `1` as well as `false`, `no`, `off` and `0`.

> **Note:** PulseAudio does not perform tilde expansion on paths in this file. Use absolute paths for any files.

| Option | Description |
|---|---|
| daemonize | Controls whether the server will daemonize itself and return. Set to `no` when debugging so you can see the debugging information on the terminal. |
| resample-method | Which resampler to use when audio with incompatible sample rates needs to be passed between modules (e.g. playback of 96kHz audio on hardware which only supports 48kHz). The available resamplers can be listed with `pulseaudio --dump-resample-methods`. Choose the best tradeoff between CPU usage and audio quality for the present use-case.<br>> **Tip:** In some cases PulseAudio will generate a high CPU load. This can happen when multiple streams are resampled (individually). If this is a common use-case in a workflow, it should be considered to create an additional sink at a matching sample rate which can then be fed into the main sink, resampling only once. |
| avoid-resampling | With `avoid-resampling = yes`, PulseAudio automatically configures the hardware to the sample rate which the application uses, if the hardware supports this sample rate (needs [PA 11](https://www.freedesktop.org/wiki/Software/PulseAudio/Notes/11.0/) or higher)<br>> **Warning:** Enabling this feature might cause audio distortion, therefore it is disabled by default, see the [release notes](https://www.freedesktop.org/wiki/Software/PulseAudio/Notes/11.0/) for more information. |
| enable-remixing | When the input and output have a different channel count (for example, outputting a 6 channel movie into a stereo sink), PulseAudio can either remix all the channels (default, `yes`) or just trivially map the channels by their name (left goes to left, right to right, all others ignored) when `no`. |
| system-instance | If set to `yes`, run the daemon as a [system-wide](https://www.freedesktop.org/wiki/Software/PulseAudio/Documentation/User/SystemWide/) instance. [Highly discouraged](https://www.freedesktop.org/wiki/Software/PulseAudio/Documentation/User/WhatIsWrongWithSystemWide/) as it can introduce security issues. Useful on [Multiseat](../Xorg_multiseat.md) systems, or headless systems that have no real local users. Defaults to `no`. |
| flat-volumes | If set to `yes`, scales the device-volume with the volume of the "loudest" application. For example, raising the VoIP call volume will raise the hardware volume and adjust the music-player volume so it stays where it was, without having to lower the volume of the music-player manually. Defaults to `no`.<br>> **Note:** When enabled, this can sometimes be confusing and some applications, unaware of this feature, can set their volume to 100% at startup, potentially blowing your speakers or your ears. |
| realtime-scheduling | If your [kernel](../Kernel.md) supports realtime scheduling (i.e. [realtime kernel](../Realtime_kernel.md)), set this to `yes` to ensure PulseAudio can deliver low-latency glitch-free playback. You can adjust `realtime-priority` as well to have it use the correct priority, especially when [JACK](../JACK_Audio_Connection_Kit.md) is also running on the system. |
| nice-level | Since PulseAudio runs in userspace and involves inter-process communication, audio can be subject to dropouts if the daemon does not have enough CPU time to process the audio. The default usually is enough, but can be tweaked to give PulseAudio the wanted priority over (or below) other applications. |
| exit-idle-time | If you want to run PulseAudio only when needed and use ALSA otherwise, you can set a delay in seconds after which the daemon will automatically shutdown after all clients are disconnected. Set it to -1 to disable this feature. |
| log-level | When debugging, you may want to increase the logging level of the daemon to see exactly why a specific module fails to load. High logging levels will sometimes print useful information such as detected minimum latency for the system, which can then be used to tweak `default-fragments` and `default-fragment-size-msec`. |
| default-sample-format | This usually does not need to be changed, but if your sound card's native format is different, performance and quality can be improved by setting the right format here. |
| default-sample-rate | The default sample rate used by PulseAudio unless overriden at module level. Change this if your sound card does not support 44100Hz or if you wish to upsample all audio. See previous note about CPU usage. |
| alternate-sample-rate | To fix a common limitation where movies at 48000Hz were needlessly downsampled to 44100Hz, some modules support changing their sample rate dynamically to avoid resampling when possible. See manual for more in-depth information. This usually does not need to be changed. |
| default-sample-channels | The default number of channels when not specified. Usually do not need any change as you can configure more channels on per-module basis. |
| default-fragments | Audio samples are split into multiple fragments of `default-fragment-size-msec` each. The larger the buffer is, the less likely audio will skip when the system is overloaded. On the downside this will increase the overall latency. Increase this value if you have issues. |
| default-fragment-size-msec | The size in milliseconds of each fragment. This is the amount of data that will be processed at once by the daemon. |

### default.pa

This file is a startup script and is used to configure modules. It is actually parsed and read after the daemon has finished initializing and additional commands can be sent at runtime using [pactl(1)](https://man.archlinux.org/man/pactl.1) or [pacmd(1)](https://man.archlinux.org/man/pacmd.1). The startup script can also be provided on the command line by starting PulseAudio in a terminal using `pulseaudio -nC`. This will make the daemon load the CLI module and will accept the configuration directly from the command line, and output resulting information or error messages on the same terminal. This can be useful when debugging the daemon or just to test various modules before setting them permanently on disk. The manual page is quite self-explanatory, consult [pulse-cli-syntax(5)](https://man.archlinux.org/man/pulse-cli-syntax.5) for the details of the syntax.

The default configuration also loads `module-gsettings` to apply settings specified by [paprefs](https://archlinux.org/packages/?name=paprefs).

> **Tip:**
> - Rather than being a complete copy, `~/.config/pulse/default.pa` can start with the line `.include /etc/pulse/default.pa` and then just override the defaults.
> - Run `pacmd list-sinks | grep -Ei 'index:|name:'` to list available sinks. The present default sink is marked with an asterisk.
> - Edit `~/.config/pulse/default.pa` to insert/alter the set-default-sink command using the sink's name as the numbering cannot be guaranteed repeatable.

### system.pa

This file is a startup script used in place of `default.pa` when PulseAudio is running in system-wide mode.

### client.conf

This is the configuration file read by every PulseAudio client application. It is used to configure runtime options for individual clients. It can be used to set and configure the default sink and source statically as well as allowing (or disallowing) clients to automatically start the server if not currently running. If autospawn is enabled, clients will automatically start PulseAudio if it is not already running when a client attempts to connect to it. This can be useful if you do not want PulseAudio to always be running to conserve system resources. Otherwise, you really should have it start with your X11 session.

## Configuration command

The main command to configure a server during runtime is `pacmd`. Run `pacmd --help` for a list options, or just run `pacmd` to enter the shell interactive mode and `Ctrl+d` to exit. All modifications will immediately be applied.

Once your new settings have been tested and meet your needs, edit the `default.pa` accordingly to make the change persistent. See [PulseAudio/Examples](Examples.md) for some basic settings.

> **Tip:** Leave the `load-module module-default-device-restore` line in the `default.pa` file untouched. It will allow you to restart the server in its default state, thus dismissing any wrong setting.

It is important to understand that the "sources" (processes, capture devices) and "sinks" (sound cards, servers, other processes) accessible and selectable through PulseAudio depend upon the current hardware "Profile" selected. These "Profiles" are those ALSA "pcms" listed by the command `aplay -L`, and more specifically by the command `pacmd list-cards`, which will include a line "index:", a list beginning "profiles:", and a line "active profile: \<...>" in the output, among other things. "Profiles" correspond to different card input/output configurations, notably the number of available input/output channels.

The "active profile" can be set with the command `pacmd set-card-profile INDEX PROFILE`, with *no* comma separating INDEX and PROFILE, where INDEX is just the number on the line "index:" and a PROFILE name is everything shown from the beginning of any line under "profiles:" to just *before* the colon and first space, as shown by the command `pacmd list-cards`. For instance, `pacmd set-card-profile 0 output:analog-stereo+input:analog-stereo`.

It may be easier to select a "profile" with a graphical tool like [pavucontrol](https://archlinux.org/packages/?name=pavucontrol), under the *Configuration* tab, or KDE System Settings, under the *Sound* tab. Each audio "card", which are those devices listed by the command `aplay -l`, or again by the command `pacmd list-cards`, will have its own selectable "profile". When a "profile" has been selected, the then available "sources" and "sinks" can be seen by using the commands `pacmd list-sources` and `pacmd list-sinks`. Note that the "index" of the available sources and sinks will change each time a card profile is changed.

The selected "Profile" can be an issue for some applications, especially the Adobe Flash players, typically `/usr/lib/mozilla/plugins/libflashplayer.so` and `/usr/lib/PepperFlash/libpepflashplayer.so`. Often, these Flash players will only work when one of the Stereo profiles is selected, and otherwise, will play video with no sound, or will simply "crash". When all else fails, you might try selecting a different profile.

Of course, when configuring some variation of Surround Sound in PulseAudio, the appropriate Surround profile will have to be selected, before Surround Sound will work, or in order to do things like remap the speaker channels.

If the only profile you seem to have is "HiFi", this means that you are using [ALSA Use Case Manager](https://www.alsa-project.org/alsa-doc/alsa-lib/group__ucm__conf.html) profiles instead of PulseAudio profiles. See [PulseAudio/Examples#Disabling UCM/"HiFi"](Examples/surround-sound-systems.md#disabling-ucmhifi) for information on how to get back to using PulseAudio profiles.

## Connection and authentication

Since PulseAudio runs as a daemon as the current user, clients needs to know where to find the daemon socket to connect to it as well as a shared random cookie file clients use to authenticate with it. By default, clients should be able to locate the daemon without problem using environment variables, X11 root window properties, the `default-server` option in `client.conf` and finally by trying the default location `$XDG_RUNTIME_DIR/pulse/native` (typically `unix:/run/user/user-id/pulse/native`). However, if you have clients that needs to access PulseAudio outside of your X11 session like [mpd](../Music_Player_Daemon.md) running as a different user, you will need to tell it how to connect to your PulseAudio instance. See [PulseAudio/Examples#Allowing multiple users to share a PulseAudio daemon](Examples/allowing-multiple-users-to-share-a-pulseaudio-daemon.md) for a complete example. An authentication cookie containing random bytes is enabled by default to ensure audio does not leak from one user to another on a multi-user system. If you already control who can access the server using user/group permissions, you can disable the cookie by passing `auth-cookie-enabled=0` to `module-native-protocol-unix`.

### Environment variables

These two variables are the important ones in order for libpulse clients to locate PulseAudio if you moved its socket to somewhere else. See [pulseaudio(1)](https://man.archlinux.org/man/pulseaudio.1) for more details and other useful environment variables clients will read.

| Variable | Definition |
|---|---|
| `PULSE_SERVER` | Defines where the server is. It takes a protocol prefix like `unix:` or `tcp` followed by the path or IP of the server. Example: `unix:/home/pulse/native-sock`. |
| `PULSE_COOKIE` | Point this to the location of a file that contains the random cookie generated by PulseAudio. This file will be read by clients and its content sent to the server, thus the file has to be readable by all audio clients. It does not need to be the same file, as long as its content matches the one the daemon uses. |

### X11 properties

When using SSH X11 forwarding (i.e. when the `DISPLAY` and `SSH_CONNECTION` [environment variables](../Environment_variables.md) are present), libpulse clients also use window properties on the root window of the X11 server to help find the daemon.

X11 properties can be queried using `xprop -root`, or with `pax11publish -d` to read pulse-specific properties. `pax11publish` can also be used to update the properties from environment variables (`pax11publish -e`, or `pax11publish -r` to remove them entirely). If possible, it is recommended to let PulseAudio do it by itself using the `module-x11-publish` module or the `start-pulseaudio-x11` command.

| Variable | Definition |
|---|---|
| `PULSE_SERVER` | String value (`xprop -root -f PULSE_SERVER 8s -set PULSE_SERVER 127.0.0.1:4713` or `pax11publish -e -S 127.0.0.1:4713`), works the same as the environment variable of the same name. |
| `PULSE_COOKIE` | String value that contains the hexadecimal representation of the authentication cookie. |
