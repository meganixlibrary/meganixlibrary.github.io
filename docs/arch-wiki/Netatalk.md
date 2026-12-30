---
title: "Netatalk"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Netatalk"
license: "GFDL-1.3-or-later"
categories: ["Networking"]
revision: 813118
updated: "2024-07-29"
---

# Netatalk

[Netatalk](https://netatalk.io/) is a free, open-source implementation of the Apple Filing Protocol (AFP). It allows Unix-like operating systems to serve as file servers for Macintosh computers.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [netatalk](https://aur.archlinux.org/packages/netatalk/) (AUR) package.

## Configuration

[Start/enable](Help/Reading.md#control-of-systemd-units) `netatalk.service`.

Besides the configuration files that are installed (and checked during upgrade), netatalk may generate two files `/etc/netatalk/afp_signature.conf` or `/var/lib/netatalk/afp_signature.conf` which holds the system UUID, and `/etc/netatalk/afp_voluuid.conf` or `/var/lib/netatalk/afp_voluuid.conf` which holds volume UUIDs for TimeMachine. These files may remain after package removal and should be kept in most cases to disambiguate the services broadcast over the local network.

Netatalk 3.x uses a single configuration file, `/etc/afp.conf`. See [afp.conf(5)](https://netatalk.io/3.2/htmldocs/afp.conf.5) and the following example (make sure processes have write access to `afpd.log`):

`/etc/afp.conf`
```
[Global]
 mimic model = TimeCapsule6,106
 log level = default:warn
 log file = /var/log/afpd.log
 hosts allow = 192.168.1.0/16

[Homes]
 basedir regex = /home

[TimeMachine]
 path = /mnt/timemachine
 valid users = tmuser
 time machine = yes

[Shared Media]
 path = /srv/share/media
 valid users = joe sam
```

> **Warning:** Avoid using symbolic links in `afp.conf`.

### Guest access

In order to allow guest **read-only** access to your shared folders, add following line to the `[Global]` section:

`/etc/afp.conf`
```
[Global]
uam list = uams_guest.so
```

To allow guest **read/write** access, first, allow read-only access as in the previous example and then add following lines to a particular share section:

`/etc/afp.conf`
```
[Your Share]
path = /mnt/public/share
rwlist = nobody
```

## iptables

If you use the [iptables](Iptables.md) package for firewall services, consider adding the following (replace `-I` with `-A` as necessary):

`Bonjour/Zeroconf`
```
iptables -I INPUT -p udp --dport mdns -d 224.0.0.251 -j ACCEPT
iptables -I OUTPUT -p udp --dport mdns -d 224.0.0.251 -j ACCEPT
```

`AFP`
```
iptables -I INPUT -p tcp --dport afpovertcp -j ACCEPT
```

`SLP`
```
iptables -I INPUT -p tcp --dport slp -j ACCEPT
iptables -I OUTPUT -p tcp --dport slp -j ACCEPT
iptables -I INPUT -p udp --dport slp -j ACCEPT
iptables -I OUTPUT -p udp --dport slp -j ACCEPT
```

`AppleTalk`
```
iptables -I INPUT -p tcp -m multiport --dport at-rtmp,at-nbp,at-echo,at-zis -j ACCEPT
iptables -I OUTPUT -p tcp -m multiport --dport at-rtmp,at-nbp,at-echo,at-zis -j ACCEPT
```

## Enable Bonjour/Zeroconf

Bonjour/Zeroconf is now a requirement of netatalk and is compiled by default. No configuration is necessary, netatalk will register its own services using the dbus link. Make sure you set `-mimicmodel` to the desired string (see `/System/Library/CoreServices/CoreTypes.bundle/Contents/Info.plist` on a Mac for a full list).

You may need to [start](Help/Reading.md#control-of-systemd-units) and [enable](Help/Reading.md#control-of-systemd-units) `avahi-daemon.service` if it is not running yet.
