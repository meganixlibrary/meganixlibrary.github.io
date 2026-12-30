---
title: "CherryMusic"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/CherryMusic"
license: "GFDL-1.3-or-later"
categories: ["Music", "Media servers", "Web applications"]
revision: 876664
updated: "2026-05-26"
---

# CherryMusic

[CherryMusic](https://github.com/devsnd/cherrymusic) is a web application that lets you remotely stream, browse and manage your music collection. It is intended to be an alternative to streaming services like Last.fm, Spotify and Grooveshark.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [cherrymusic](https://aur.archlinux.org/packages/cherrymusic/) (AUR) package.

### Optional dependencies

- Live transcoding: [lame](https://archlinux.org/packages/?name=lame), [vorbis-tools](https://archlinux.org/packages/?name=vorbis-tools), [flac](https://archlinux.org/packages/?name=flac), [faad2](https://archlinux.org/packages/?name=faad2), [mpg123](https://archlinux.org/packages/?name=mpg123), [opus-tools](https://archlinux.org/packages/?name=opus-tools) or [ffmpeg](https://archlinux.org/packages/?name=ffmpeg) (which replaces the aforementioned codecs plus adds WMA decoding)
- Automatic image resizing on displayed cover art: [imagemagick](https://archlinux.org/packages/?name=imagemagick)
- Special character search terms: [python-unidecode](https://archlinux.org/packages/?name=python-unidecode)
- GTK system tray icon: [python-gobject](https://archlinux.org/packages/?name=python-gobject)

## Configuration

### Quick start

To just get it up and running with a basic setup, issue:

```
$ cherrymusic --setup --port 8080
```

and open the address "localhost:8080" in your browser:

```
$ browser localhost:8080
```

This will let you configure the most important options from within the browser and you can set up the admin account.

If you want CherryMusic to run as a system service and to automatically start on boot, see [#systemd service file](CherryMusic.md#systemd-service-file).

### Manual setup

Start CherryMusic for the initial setup:

```
$ cherrymusic
```

On first startup CherryMusic will create its data and configuration files in `~/.local/share/cherrymusic/` and `~/.config/cherrymusic/`, print a note to *stdout* and exit. Now, edit the configuration file in `~/.config/cherrymusic/cherrymusic.conf`and change the following lines to match your setup:

`~/.config/cherrymusic/cherrymusic.conf`
```
[...]
basedir = /path/to/your/music
[...]
port = 8080
[...]
```

Open the address <http://localhost:8080> in your browser to create an admin account.

After logging in, populate the search database by clicking *Update Music Library* in the *Admin* panel.

If you want CherryMusic to run as a system service and to automatically start on boot, see [#systemd service file](CherryMusic.md#systemd-service-file).

There are many more options to configure, please see [this section](CherryMusic.md#fine-tuning).

### Fine tuning

See the man pages `cherrymusic` and `cherrymusic.conf`.

## Tips and tricks

### Symlinks in "basedir"

> **Note:** This is only useful if your music is in different locations, e.g. on an internal hard drive **and** an external hard dirve.

Probably, the most modular and flexible way of populating CherryMusic's music directory (called "basedir") is to create a dedicated directory and only symlink all paths to your music collections into that directory, e.g.:

```
$ mkdir ~/.local/share/cherrymusic/basedir
$ ln -s /path/to/musicdir1 ~/.local/share/cherrymusic/basedir/musicdir1
$ ln -s /path/to/musicdir2 ~/.local/share/cherrymusic/basedir/musicdir2
```

### systemd service file

CherryMusic does not come with a daemon yet, but [both CherryMusic AUR packages](CherryMusic.md#installation) provide a systemd service file. It can be [started](Help/Reading.md#control-of-systemd-units) as `cherrymusic@user.service`, where `user` is the user that should run CherryMusic (do not use root!).

### Running in a GNU Screen session

To keep CherryMusic running after logout, it can be run in a [GNU Screen](GNU_Screen.md) session.

```
$ screen -d -m -S cherrymusic cherrymusic
```

Since CherryMusic only writes the output to the GNU Screen session, there is nothing to control from within the session. It may be more convenient to use a [systemd service file](CherryMusic.md#systemd-service-file). However, this may still be useful for debugging.

To run it in a GNU Screen session after boot, the following [systemd](Systemd.md) service file can also be created and used:

`/etc/systemd/system/cherrymusic@.service`
```
[Unit]
Description = CherryMusic server
Requires = network.target
After = network.target

[Service]
User = %I
Type = simple
ExecStart = /usr/bin/screen -d -m -S cherrymusic /usr/bin/cherrymusic
ExecStop = /usr/bin/screen -X -S cherrymusic quit
StandardOutput = null
PrivateTmp = true
Restart = always

[Install]
WantedBy = multi-user.target
```

To finally enable and start the service, see [#systemd service file](CherryMusic.md#systemd-service-file).

### Manually adjust the search parameters of the search algorithm

The search parameters of the search algorithm can be adjusted manually via the file `cherrymusicserver/tweak.py` within your CherryMusic installation.

> **Warning:** Changing this file can potentially break CherryMusic's search function. Only proceed if you know what you are doing. It might also be a good idea to backup the file before editing.

### Bind CherryMusic to ports less than 1024 (without root access)

To bind CherryMusic (or any other application) to a port less than 1024 you normally need root access. However, you should **never run CherryMusic as root!** There are several ways around this:

- Use a [firewall](Category/Firewalls.md) for a port redirect
- Use [authbind](https://en.wikipedia.org/wiki/Authbind)
- Use [Capabilities](Capabilities.md) (more exactly [setcap](Capabilities.md#other-programs-that-benefit-from-capabilities))

For more information, see these references:

<https://serverfault.com/questions/268099/bind-to-ports-less-than-1024-without-root-access>\
<https://www.debian-administration.org/article/386/Running_network_services_as_a_non-root_user>\
<https://stackoverflow.com/questions/413807/is-there-a-way-for-non-root-processes-to-bind-to-privileged-ports-1024-on-l>

## Troubleshooting

### Missing module wsgiserver2 when using pip for installation

If the error

```
ImportError: No module named wsgiserver2
```

occurs when starting CherryMusic, probably a broken CherryPy package from pip (versions \`3.2.6\` and \`3.4.0\` seem to be affected) is used. Here is a [description of the problem](https://web.archive.org/web/20150331070859/http://alessiofanelli.com/cherrypy-pip-package-not-working-properly-frustration/). To fix this, uninstall CherryPy and reinstall:

```
$ pip uninstall cherrypy
$ pip install --no-use-wheel cherrypy
```

### Deactivate flash blocker

An active flash blocker can interfere with the web frontend. If you have trouble with things like track selection or playback, try whitelisting the server in your browser's flash blocker/plugin manager.

### CherryMusic does not load on Android Chrome

This might be due to AdBlock Plus being installed in the browser. CM does not feature any ads, so the problem is caused by this plug-in.

### Track scrolling not working behind Nginx

If track scrolling is not working in major desktop browsers behind Nginx and playback stops in the middle of the track and start over from the beginning, the Nginx module `ngx_http_proxy_module` [has to be configured](https://nginx.org/en/docs/http/ngx_http_proxy_module.html#proxy_http_version).

Change the line `proxy_http_version 1.0;` to:

`ngx_http_proxy_module`
```
[...]
proxy_http_version 1.1;
[...]
```

### No startup after unclean shutdown

When the CherryMusic service does not get stopped in a clean way, a `cherrymusic.pid` file is left around. This causes the CherryMusic service to abort when it tries to create a new PID file on start. To address this problem, a systemd [drop-in file](Systemd.md#drop-in-files) like the following can be created:

`/etc/systemd/system/cherrymusic@cherrymusic.service.d/override.conf`
```
[Service]
ExecStartPre=/usr/bin/rm -f /path/to/cherrymusic.pid
```

## See also

- [GitHub repository](https://github.com/devsnd/cherrymusic)
- <https://github.com/devsnd/cherrymusic/wiki/Setup-guide>
