---
title: "SickChill"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/SickChill"
license: "GFDL-1.3-or-later"
categories: ["Internet applications"]
revision: 782775
updated: "2023-07-08"
---

# SickChill

[SickChill](https://sickchill.github.io/) (a fork of SickRage which was [abandoned and malicious](https://lists.archlinux.org/archives/list/aur-requests@lists.archlinux.org/thread/Q6F6RWV6AFMUHB7G4POOOV7V6EIUMGKG/), which in turn was already a fork of SickBeard) is an automatic video library manager for TV Shows. It watches for new episodes of your favorite shows, and when they are posted it does its magic.

## Installation

Install [sickchill-git](https://aur.archlinux.org/packages/sickchill-git/) (AUR). It contains the application and a systemd service file.

### Running as a systemd service

[Enable/start](Help/Reading.md#control-of-systemd-units) `sickchill.service`.

### Password protecting the webui

By default, the SickChill webui running on port 8081 is not protected by a password. To set a username and password, edit the SickChill configuration file at `/opt/sickchill/data/config.ini` and change the `web_username` and `web_password` settings:

`/opt/sickchill/data/config.ini`
```
web_username =
web_password =
```

### Compatible torrent clients

For some you will need to enable the web-interface to work.

- [Transmission](Transmission.md)
- [Deluge](Deluge.md)
- [rtorrent](https://archlinux.org/packages/?name=rtorrent)
- [qbittorrent](https://archlinux.org/packages/?name=qbittorrent)
- "Black Hole" (saves .torrent files to a directory)
- uTorrent
- Synologie DS

### First time usage

SickChill is a web-application that can be accessed on <http://localhost:8081>, when SickChill reports that it does not know its version, just hit the update button. It will check for updates, restart itself and set its current version. The settings are pretty straightforward. If you already have a storage of series, just point SickChill to it and it will analyze it and try to add your already downloaded series to its own list.
