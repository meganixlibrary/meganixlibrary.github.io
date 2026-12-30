---
title: "Iptv.org EPG Grabber"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Iptv.org_EPG_Grabber"
license: "GFDL-1.3-or-later"
categories: ["Television"]
revision: 880337
updated: "2026-06-29"
---

# Iptv.org EPG Grabber

[Iptv.org EPG Grabber](https://github.com/iptv-org/epg/) is a nodejs/html application with utilities for downloading the [EPG](https://en.wikipedia.org/wiki/EPG) for thousands of TV channels from hundreds of sources. It can later be used by [Kodi](Kodi.md), [MythTV](MythTV.md), [Tvheadend](Tvheadend.md) and other compatible Television and Home Theater front-end media players.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [iptvorg-epg-git](https://aur.archlinux.org/packages/iptvorg-epg-git/) (AUR) package.

## Usage

First step is to create a working directory for `iptvorg-epg` EPG grabber. The working directory will be saved to the home directory of the active user or to a chosen path. All configuration and output files are stored in the working directory.

To create a working directory type:

```
# iptvorg-epg -d /path/to/working_directory
```

At this point all necessary files are created and it's now possible to grab EPG data from a chosen site or custom channels xml configuration file.

To generate EPG guide file (default:`guide.xml`), type:

```
# iptvorg-epg -d /path/to/working_directory -s my.site.example
```

In addition to the command above, it can be combined with `--gzip`, `--days days` and `-o, --output file`.

For a full listing of the active [sites](https://github.com/iptv-org/epg/blob/master/SITES.md) (including status), type:

```
# iptvorg-epg -ps
```

For a full usage information, type:

```
# iptvorg-epg --help
```

### Custom channels list

With custom channels list it is possible to use multiple channels from multiple sites lists. An example XML file is included in the working directory called `my.channels.xml`. Make sure to place any custom XML channels file inside the working directory.

To generate a custom EPG guide file, type:

```
# iptvorg-epg -d /path/to/working_directory -c my.channels.xml
```

## Configuration

Iptvorg-epg can be run in different ways, both manually and automated. For automated solutions custom scripts and systemd unit can be used. It is also possible to run the EPG grabber with the command `sudo -u username iptvorg-epg`...

Here is an example systemd service to run with iptvorg-epg:

`/usr/lib/systemd/system/iptvorg-epg.service`
```
[Unit]
Description=Creates EPG guide file in /path/to/guide.xml
Requires=network-online.target
After=network-online.target

[Service]
ExecStart=/my/custom/script.sh

[Install]
WantedBy=multi-user.target
```

This can be combined with a timer (runs every day at 6:00) like this:

`/usr/lib/systemd/system/iptvorg-epg.timer`
```
[Timer]
Persistent=true
OnCalendar=*-*-* 06:00:00
Unit=iptvorg-epg.service

[Install]
WantedBy=timers.target
```

Remember to [enable/start](Help/Reading.md#control-of-systemd-units) any custom systemd services.

## See also

- [Official website](https://iptv-org.github.io/)\]
- [Official EPG website README](https://github.com/iptv-org/epg#readme)
