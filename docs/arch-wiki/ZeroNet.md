---
title: "ZeroNet"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/ZeroNet"
license: "GFDL-1.3-or-later"
categories: ["Internet applications"]
revision: 847854
updated: "2025-10-02"
---

# ZeroNet

[ZeroNet](https://zeronet.io/) gives access to "open, free and uncensorable websites, using Bitcoin cryptography and the BitTorrent network".

> **Warning:** Please exercise caution when utilizing this project. The original repository appears to be abandoned, and its vulnerabilities remain unresolved. See [Talk:ZeroNet#abandoned project](https://wiki.archlinux.org/title/Talk:ZeroNet#abandoned_project). Use any forks at your own risk.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [zeronet](https://aur.archlinux.org/packages/zeronet/) (AUR) package.

## Configuration

### Starting

To start ZeroNet [start/enable](Help/Reading.md#control-of-systemd-units) `zeronet.service`.

### Tor

By default, ZeroNet uses clearnet and Tor if available. To enable Tor support you first need to install [Tor](Tor.md). Then, give ZeroNet access to control Tor using the following instructions.

```
# usermod -a -G tor zeronet
```

[Append](Help/Reading.md#append-add-create-edit) or edit the following options in `/etc/tor/torrc`:

`/etc/tor/torrc`
```
ControlPort 9051
DataDirectoryGroupReadable 1
CacheDirectoryGroupReadable 1
CookieAuthentication 1
CookieAuthFileGroupReadable 1
CookieAuthFile /var/lib/tor/control_auth_cookie
```

You may also want to [start/enable](Help/Reading.md#control-of-systemd-units) `tor.service`.

Check the Tor file permissions:

```
# stat -c %a /var/lib/tor
```

This should print `750`. if not, run

```
# chmod 0750 /var/lib/tor
```

To force all ZeroNet connections through Tor, append to your `/etc/zeronet.conf` file

`/etc/zeronet.conf`
```
tor = always
```

## Creating ZeroNet sites

All operations, including editing ZeroNet site files, should be done as user `zeronet`. Use `--config_file` to specify the configuration file. `/etc/zeronet.conf` use `/var/lib/zeronet` as data directory by default. For example:

```
[zeronet]$ python zeronet.py --config_file /etc/zeronet.conf
```

All sites you create will have their initial data folder setup in `/var/lib/zeronet/address`. For more information on how to create a Zite, please follow the guidelines on the [ZeroNet FAQ](https://zeronet.readthedocs.io/en/latest/using_zeronet/create_new_site/).

## See also

- [Official ZeroNet website](https://zeronet.io/)
- [ZeroNet - Read the Docs](https://zeronet.readthedocs.io/en/latest/)
