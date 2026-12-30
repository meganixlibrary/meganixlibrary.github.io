---
title: "Music Player Daemon/Tips and tricks"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Music_Player_Daemon/Tips_and_tricks"
license: "GFDL-1.3-or-later"
aliases: ["Music Player Daemon/Tips and Tricks"]
categories: ["Music"]
revision: 860336
updated: "2026-01-06"
---

# Music Player Daemon/Tips and tricks

Go back to [Music Player Daemon](../Music_Player_Daemon.md).

## Organizing library

MPD does not manage your library. Check out [beets](https://archlinux.org/packages/?name=beets) or [picard](https://archlinux.org/packages/?name=picard).

## Last.fm/Libre.fm scrobbling

> **Note:** mpd release 0.18 removed Last.fm [support](http://git.musicpd.org/cgit/master/mpd.git/tree/NEWS). However, some clients offer scrobbling independent of mpd.

To scrobble your songs to [Last.fm](https://www.last.fm) or [Libre.fm](https://libre.fm) when using MPD, there are several possibilities.

### mpdas

[mpdas](http://50hz.ws/mpdas/) is an AudioScrobbler client for MPD written in C++. It uses [curl](https://archlinux.org/packages/?name=curl) and [libmpd](https://archlinux.org/packages/?name=libmpd). mpdas supports the latest AudioScrobbler protocol (2.0) and will also cache unscrobbled plays in `~/.mpdascache` if there is no network connectivity.

The [mpdas](https://aur.archlinux.org/packages/mpdas/) (AUR) package is available.

Configuration of mpdas is very simple, see the official [README](https://github.com/hrkfdn/mpdas/blob/master/README.md). A very basic example of `/etc/mpdasrc` is also available as `/etc/mpdasrc`.

To autostart *mpdas* along with *mpd*, add an entry for it into the file in which you start *mpd* (e.g. [xinitrc](../Xinit.md#xinitrc)):

```
[[ -z $(pgrep -xU $UID mpdas) ]] && mpdas &
```

When *mpd* is [started as a systemd user service](../Music_Player_Daemon.md#autostart-with-systemd), it is better to [start](../Help/Reading.md#control-of-systemd-units) *mpdas* as a [user unit](../Systemd/User.md) too.

> **Tip:** If you get a failed `mpdas.service` after system startup, consider using [socket activation](../Music_Player_Daemon.md#socket-activation) with `mpd.socket` instead.

### mpdscribble

[mpdscribble](https://archlinux.org/packages/?name=mpdscribble) is a daemon that is arguably the best alternative, because it is the semi-official MPD scrobbler and uses the new "idle" feature in MPD for more accurate scrobbling. Also, you do not need root access to configure it, because it does not need any changes to `/etc` at all. Visit [the official website](https://www.musicpd.org/clients/mpdscribble/) for more information.

A sample configuration is included: `/usr/share/mpdscribble/mpdscribble.conf.example`, copy it to `~/.mpdscribble/mpdscribble.conf` and edit to suit.

> **Note:** Trailing comments are not supported by its parser. Write them in their own lines.

Your password can also be in the form of an md5hash:

```
echo -n "password" | md5sum | cut -f 1 -d " "
```

To autostart *mpdscribble* you can use the `mpdscribble.service` under systemd user instance. See [systemd/User](../Systemd/User.md) for details.

Alternatively you can autostart *mpdscribble* along with *mpd*, add an entry for it into the file in which you start *mpd* (e.g. `~/.xinitrc`):

```
[[ -z $(pgrep -xU $UID mpdscribble) ]] && mpdscribble &
```

> **Note:** If you get a `[last.fm] handshake failed, username or password incorrect (BADAUTH)` error, make sure your username and password are correct, and that your password is not [32 characters long](https://bugs.musicpd.org/view.php?id=3836) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2025-08-16—SSL error\].

### Sonata

Sonata has built-in support for scrobbling, although that requires the program to run the whole time. Additionally, Sonata does not cache the songs if they cannot be forwarded to Last.fm at the time of playing, meaning they will not be added to the statistics.

### YAMS

[YAMS](https://github.com/Berulacks/yams/) is a Last.FM scrobbling daemon for MPD written in Python.

As it is written for v2.0 of Last.FM's [scrobbling API](https://www.last.fm/api/scrobbling), YAMS does not store your username or password locally, but opts to use a cookie instead. Similar to other scrobblers, YAMS can save failed scrobbles and upload them at a later date. It also offers a decent amount of configuration options for when/how a scrobble should be made (including ignoring duplicate scrobbles when a track is played multiple times in a row).

The [python-yams](https://aur.archlinux.org/packages/python-yams/) (AUR) package is available.

In order to authenticate, the user *must* run the `yams` command in an interactive terminal, at least once, and follow the printed instructions.

Afterwards, YAMS can be started with its binary:

`yams` runs as a daemon by default (`yams -N` will run it in the foreground).

`yams -k` will kill the current running instance.

`yams -a` will attach to the current running instance's log file, allowing you to watch the daemon's output.

`yams -h` will print all command line options.

YAMS also comes with a systemd service file that can be [started](../Help/Reading.md#control-of-systemd-units) with the `yams.service` [user unit](../Systemd/User.md) after authentication is complete.

## Disable resume playback on startup

This feature is present in *mpd* after version 0.16.2. When this feature is enabled, *mpd* will always start in the "paused" state, even if a song was playing when mpd was stopped. Add the line below to enable this feature.

`mpd.conf`
```
restore_paused "yes"
```

## Example configuration: Output with 44.1 KHz at e. g. 16 bit depth, multiple programs at once

*Why these formats?* Because they are the standard format for CD audio, because ALSA on its own allows more than one program "to sound" only with dmix — which uses an inferior resampling algorithm by default — and because dmix by default resamples anything lower to 48 KHz (or whatever higher format is playing at the time). Also, some get clicking sounds if at least `mpd.conf` is not changed this way.

*What is the downside?* These settings cause *everything* (if necessary) to be resampled to this format, such as material from DVD or TV which usually is at 48 KHz. But there is no known way to have ALSA dynamically change the format, and particularly if you listen to far more CDs than anything else the occasional 48 to 44.1 is not too great a loss.

The following assumes that there are not already other settings which conflict resp. overwrite it. This applies especially to the current user's potential `~/.asoundrc` — which MPD as its own user ignores, therefore the following should go to `/etc/asound.conf`:

`/etc/asound.conf`
```
defaults.pcm.dmix.rate 44100 # Force 44.1 KHz
defaults.pcm.dmix.format S16_LE # Force 16 bits
```

`/etc/mpd.conf`
```
audio_output {
        type                    "alsa" # Use the ALSA output plugin.
	name			"your_custom_name" # Must be present and does not have to match the actual card name , e.g. what you have in /etc/asound.conf
        options                 "dev=dmixer"
        device                  "plug:dmix" # Both lines cause MPD to output to dmix
	format	        	"44100:16:2" # the actual format
	auto_resample		"no" # This bypasses ALSA's own algorithms, which generally are inferior. See below how to choose a different one.
}
```

> **Note:** MPD gives the mp3 format a special treatment at decoding: it is always put out as 24 bit. (The conversion as forced by the *format* line only comes after that.)

If one wants to leave the bit depth decision to ALSA resp. MPD, comment out resp. omit the *dmix.format* line and change the one for mpd with *format* to "44100:\*:2".

> **Note:** *Crossfading* between files decoded at two different bit depths (say, one mp3 and one 16 bit flac) does not work unless conversion is active.

## Control MPD with lirc

There are already some clients designed for communications between lircd and MPD, however, as far as the practical use, they are not very useful since their functions are limited.

It is recommended to use mpc with irexec. mpc is a command line player which only sends the command to MPD and exits immediately, which is perfect for irexec, the command runner included in lirc. What irexec does is that it runs a specified command once received a remote control button.

First of all, please setup your remotes as referred to the [LIRC](../LIRC.md) article.

Edit your favored lirc startup configuration file, default location is `~/.lircrc`.

Fill the file with the following pattern:

```
begin
     prog = irexec
     button = <button_name>
     config = <command_to_run>
     repeat = <0 or 1>
end
```

An example:

```
## irexec
begin
     prog = irexec
     button = play_pause
     config = mpc toggle
     repeat = 0
end

begin
     prog = irexec
     button = stop
     config = mpc stop
     repeat = 0
end
begin
     prog = irexec
     button = previous
     config = mpc prev
     repeat = 0
end
begin
     prog = irexec
     button = next
     config = mpc next
     repeat = 0
end
begin
     prog = irexec
     button = volup
     config = mpc volume +2
     repeat = 1
end
begin
     prog = irexec
     button = voldown
     config = mpc volume -2
     repeat = 1
end
begin
     prog = irexec
     button = pbc
     config = mpc random
     repeat = 0
end
begin
     prog = irexec
     button = pdvd
     config = mpc update
     repeat = 0
end
begin
     prog = irexec
     button = right
     config = mpc seek +00:00:05
     repeat = 0
end
begin
     prog = irexec
     button = left
     config = mpc seek -00:00:05
     repeat = 0
end
begin
     prog = irexec
     button = up
     config = mpc seek +1%
     repeat = 0
end
begin
     prog = irexec
     button = down
     config = mpc seek -1%
     repeat = 0
end
```

There are more functions for mpc, run [mpc(1)](https://man.archlinux.org/man/mpc.1) for more info.

## PulseAudio

### Local (as your own user)

No special options are required; just add a pulse output as described in the comments of mpd's configuration file.

### Local (with separate mpd user)

When run as its own user as per the wiki instructions, mpd will be unable to send sound to another user's pulseaudio server. Rather than setting up pulseaudio as a system-wide daemon, a practice strongly discouraged by upstream, you can instead configure mpd to use pulseaudio's TCP module to send sound to localhost:

First, edit the PulseAudio configuration - either the user configuration in `$XDG_CONFIG_HOME/pulse/default.pa` (typically `~/.config/pulse/default.pa`) if it exists, otherwise the system-wide configuration file in `/etc/pulse/default.pa` and uncomment the TCP module and set 127.0.0.1 as an allowed IP address like this:

```
### Network access (may be configured with paprefs, so leave this commented
### here if you plan to use paprefs)
#load-module module-esound-protocol-tcp
load-module module-native-protocol-tcp auth-ip-acl=127.0.0.1
#load-module module-zeroconf-publish
```

Additional IP ranges in cidr notation may be added using `;` as the separator. Once this is complete, restart pulseaudio:

```
$ pulseaudio --kill
$ pulseaudio --start -or- start-pulseaudio-x11/kde
```

Next, edit `/etc/mpd.conf` and add a new pulse output pointing to 127.0.0.1 as a "remote" server:

```
audio_output {
       type		"pulse"
       name		"Local Music Player Daemon"
       server		"127.0.0.1"
}
```

Once this is added, restart mpd.

You should now have a working local mpd, usable by all users whose pulseaudio servers allow sound from 127.0.0.1.

### Remote

As with any PulseAudio-enabled program, mpd can send sound over the network. The complete PulseAudio system is not required on the server running mpd; [libpulse](https://archlinux.org/packages/?name=libpulse) is the only requirement to act as a source and is already a dependency of mpd.

In order to send audio from mpd to another computer follow the directions above, editing `/etc/mpd.conf` on the server running mpd using the IP address of the target computer and `/etc/pulse/default.pa` or `$XDG_CONFIG_HOME/default.pa` (typically `~/.config/pulse/default.pa`) on the target computer using the IP address of the server.

Once this is done, the server's mpd source should show up on the target computer while playing or paused as a normal source able to be rerouted and controlled as usual; there will be no visible source on the target while mpd is stopped.

## Cue files

No additional steps are needed for cue support in mpd since 0.17. MPD has its own integrated parser which works with both external and embedded cue sheets. For example, the command `$ mpc load albumx/x.cue` loads the file `music_directory/albumx/x.cue` as playlist; or in the case of an CUESHEET tag, `$ mpc load albumx/x.flac`.

Client support of cue files is a bit limited. Two available programs that do support CUE files are [cantata](https://aur.archlinux.org/packages/cantata/) (AUR) and [ncmpcpp](../Ncmpcpp.md).

## HTTP streaming

Since version 0.15 there is a built-in HTTP streaming daemon/server that comes with MPD. This allows MPD to broadcast its music to HTTP clients.

This is not meant to be used as a streaming solution (e.g. replacement of Spotify, Deezer, etc.). First, it only allows one stream to be played, so multiple users cannot listen at the same time to different music. Second, MPD buffers audio a lot so that it plays reliably even when the client drops the connection for a while, therefore it introduces a non-negligeable latency when changing songs. To use MPD as a streaming solution, see [#Music streaming with the satellite setup](Tips_and_tricks.md#music-streaming-with-the-satellite-setup).

### Configuration

To activate this server simply set it as output device in mpd.conf:

```
audio_output {
	type		"httpd"
	name		"My HTTP Stream"
	encoder		"opus"		# optional
	port		"8000"
#	quality		"5.0"			# do not define if bitrate is defined
	bitrate		"128000"			# do not define if quality is defined
	format		"48000:16:1"
	always_on       "yes"			# prevent MPD from disconnecting all listeners when playback is stopped.
	tags            "yes"			# httpd supports sending tags to listening streams.
}
```

#### Format

MPD supports several encoding formats. See what your MPD supports with:

```
$ mpd --version
```

### Use

Then to listen to this stream simply open the URL of your mpd server (along with the specified port) in your favorite music player. Note: You may have to specify the file format of the stream using an appropriate file extension in the URL. For example, using Winamp 5.5, You would use <http://192.168.1.2:8000/mpd.ogg> rather than <http://192.168.1.2:8000/>.

To use mpd to connect to the stream from another computer:

```
mpc add http://192.168.1.2:8000
```

## Music streaming with the satellite setup

While [#HTTP streaming](Tips_and_tricks.md#http-streaming) allows the user to broadcast its music over HTTP, the satellite setup allows multiple users to listen to different songs at the same time, on separate machines.

### Topology

The satellite setup involves two or more machines: a *server* and multiple *clients*. The *server* is typically the machine that has the music files. It runs an MPD instance that will browse these files and build a database. The *clients* are the machines that will actually play the music (e.g. your phone or your laptop). They will also run MPD instances, though these ones will fetch the database from the server MPD and play the music. You might notice that MPD on the server is not necessary, however it greatly increases the speed to list all songs, as the client's MPD will not have to browse all the files remotely.

Besides, you will need a way for the server to make the music files available to the clients. MPD supports multiple [storage plugins](https://www.musicpd.org/doc/html/plugins.html#storage-plugins) to fetch the music with. For example, if you choose the curl plugin, you will need a [WebDAV](../WebDAV.md) server on the server.

Finally, you will need a secure communication tunnel between the server and each client. This is because the protocol used to control MPD is not encrypted and does not provide authentication. A [VPN](../Category/Virtual_Private_Network.md) or a SSH tunnel will be useful here.

### Configuration

On the server, write the configuration file for the MPD instance that will build the database:

`/etc/mpd.conf`
```
pid_file            "/run/mpd/mpd.pid"
playlist_directory  "/var/lib/mpd/playlists"
music_directory     "/path/to/your/music/"

database {
    plugin           "simple"
    path             "/var/lib/mpd/mpd.db"
    cache_directory  "/var/lib/mpd/cache"
}

audio_output {
    type  "null"
    name  "This server does not need to play music, but it can"
}
```

Then, setup either the [WebDAV](../WebDAV.md) server, the [NFS](../NFS.md) server or the [Samba](../Samba.md) share.

On each client, write the configuration file for the MPD instance that will play the music:

`/etc/mpd.conf`
```
pid_file            "/run/mpd/mpd.pid"
playlist_directory  "/var/lib/mpd/playlists"

# WebDAV setup
music_directory     "https://optional_user:optional_password@example.com/path/to/your/music/"

# NFS setup
music_directory     "nfs://example.com/path/to/your/music/"

# Samba setup
music_directory     "smb://example.com/path/to/your/music/"

# Note the proxy here
database {
    plugin  "proxy"
    host    "example.com"
    port    "6600"
}

audio_output {
    type  "alsa"
    name  "Some output name"
}
```

> **Note:**
> - libsmbclient has a serious bug which causes MPD to crash, and therefore this plugin is disabled by default and should not be used until the bug is fixed [\[1\]](https://bugzilla.samba.org/show_bug.cgi?id=11413) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2025-08-16—HTTP 426\]
> - On Android the configuration file needs to be at the root of the user storage, alongside the `Android` folder. Also, files MPD writes to need to lie in the application folder, generally in `/data`. For example:
>
> `/storage/emulated/0/mpd.conf`
> ```
> music_directory  "http://example.com/Music"
> log_file         "/data/user/0/org.musicpd/cache/log"
> state_file       "/data/user/0/org.musicpd/cache/state"
>
> audio_output {
>     type  "sles"
>     name  "Android only supports OpenSL ES"
> }
> ```

## MPRIS support

See also [MPRIS](../MPRIS.md).

### mpDris2

Install the [mpdris2](https://aur.archlinux.org/packages/mpdris2/) (AUR) package. It runs in the user session and monitors the mpd server.

Copy the default configuration file from `/usr/share/doc/mpdris2/mpDris2.conf` to `~/.config/mpDris2/mpDris2.conf`. Edit it as needed.

After installation, you can [start/enable](../Help/Reading.md#control-of-systemd-units) the `mpDris2.service` [user unit](../Systemd/User.md).

### mpd-mpris

Install the [mpd-mpris](https://archlinux.org/packages/?name=mpd-mpris) package.

After installation, you can [start/enable](../Help/Reading.md#control-of-systemd-units) the `mpd-mpris.service` [user unit](../Systemd/User.md).

By default mpd-mpris connects to `localhost:6600` (which is the default host/port of [mpd](../Music_Player_Daemon.md)). To change this settings copy `/usr/lib/systemd/user/mpd-mpris.service` to `~/.config/systemd/user/` then edit run parameters as needed.

## Notifications

The [mpdris2](https://aur.archlinux.org/packages/mpdris2/) (AUR) package optionally supports displaying graphical notifications. If you do not want [mpris](https://specifications.freedesktop.org/mpris-spec/latest/) support and are looking for a more *lightweight* or *specific* option, here are some alternatives:

### musnify-mpd

[musnify-mpd](https://github.com/felipemarinho97/musnify-mpd) is a simple [python](../Python.md) script that provides notification support for [Music Player Daemon](../Music_Player_Daemon.md) using [libnotify](https://archlinux.org/packages/?name=libnotify). It can also display the album covers loaded from *last fm* or load it from the user-local music library.

The [musnify-mpd](https://aur.archlinux.org/packages/musnify-mpd/) (AUR) package is available.

After installation you may want to configure your mpd **host** and **port**. To do this copy the ".example" file into `~/.config/musnify-mpd`

```
$ mkdir ~/.config/musnify-mpd 
$ cp /usr/share/doc/musnify-mpd/musnify-mpdconfig.example ~/.config/musnify-mpd/musnify-mpd.config
```

Example configuration:

`~/.config/musnify-mpd/musnify-mpd.config`
```
[mpd]
host = localhost
port = 6600

# This is where musnify-mpd will look for when searching the local album covers.
musiclibrary = ~/Music
#

[apiKey]
# If you want to fetch the album covers from LastFm,
# enable this option and provide a apiKey.
# You can get your apiKey here: https://www.last.fm/api/account/create
#
# lastfm = YOUR_LASTFM_API_KEY
```

To enable artworks from last.fm, you will need to edit `~/.config/musnify-mpd` and provide a apiKey. You can create your apiKey [here](https://www.last.fm/api/account/create)

### mpd-notification

Notify about tracks played by [mpd](https://archlinux.org/packages/?name=mpd). This runs in the background and produces notifications whenever mpd produces an event (e.g. new track is played, playback paused or stopped). This also supports local or `.mp3` album artworks.

The [mpd-notification](https://aur.archlinux.org/packages/mpd-notification/) (AUR) package is available.

After installation, just run `mpd-notification` to run it once. The `mpd-notification.service` [user unit](../Systemd/User.md) can be [enabled](../Help/Reading.md#control-of-systemd-units) to start it automatically.

## Adding a separate volume control (ALSA)

While MPD does not allow you to adjust its own volume by default (`mpc volume` affects global volume), you can easily make a MPD-specific volume slider using the *softvol* [ALSA](../Advanced_Linux_Sound_Architecture.md) module. Just add this to `asound.conf`:

```
pcm.mpd {
    type softvol
    slave.pcm "default"
    control.name "MPD Playback Volume"
    control.card 0
}
```

And link it to MPD:

`mpd.conf`
```
audio_output {
    type "alsa"
    name "ALSA"
    device "mpd"
    mixer_control "MPD"
}
```

Afterwards you should be able to adjust song volume both through `mpc` and `amixer`. (You may need to reboot for the control to work properly.)

## Control the remote mpd server

To control the remote mpd server, if you have an ssh server on the same machine, you can login and use [ncmpcpp](../Ncmpcpp.md) to control it.

Or, if your mpd server is listening on an accessible interface/port (`$ ss -p -l -t` on the mpd machine will show mpd listening on 0.0.0.0, for example) then you can set the MPD_HOST variable which directs a local client like mpc to the remote server.

```
$ export MPD_HOST=ip.of.server
$ export MPD_PORT=6600      # optional
$ mpc play
```
