---
title: "SABnzbd"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/SABnzbd"
license: "GFDL-1.3-or-later"
categories: ["Usenet clients"]
revision: 834608
updated: "2025-05-26"
---

# SABnzbd

SABnzbd is an open-source binary newsreader written in Python.

From [sabnzbd.org](https://sabnzbd.org/):

It's totally free, incredibly easy to use, and works practically everywhere. SABnzbd makes Usenet as simple and streamlined as possible by automating everything we can. All you have to do is add an .nzb. SABnzbd takes over from there, where it will be automatically downloaded, verified, repaired, extracted and filed away with zero human interaction.

## Installation

[Install](Help/Reading.md#installation-of-packages) [sabnzbd](https://aur.archlinux.org/packages/sabnzbd/) (AUR) or [sabnzbd-git](https://aur.archlinux.org/packages/sabnzbd-git/) (AUR).

### SSL Support

[Install](Help/Reading.md#installation-of-packages) [python-pyopenssl](https://archlinux.org/packages/?name=python-pyopenssl) to enable SSL support for news servers:

- Transmission of data from the server to the NNTP client is encrypted, protecting your privacy
- Decreasing the chances of throttling NNTP traffic done by the ISP.

### Archive unpacking

- [Install](Help/Reading.md#installation-of-packages) [7zip](https://archlinux.org/packages/?name=7zip) and [unzip](https://archlinux.org/packages/?name=unzip) to allow unpacking of archives.

## Usage

SABnzbd is able to run globally (settings apply to all users) and locally (per user settings). The way of setting up SABnzbd depends on the way it is intended to be used. A local configuration may prove more useful on a desktop system when used by several people simultaneously.

> **Note:** Both [sabnzbd](https://aur.archlinux.org/packages/sabnzbd/) (AUR) and [sabnzbd-git](https://aur.archlinux.org/packages/sabnzbd-git/) (AUR) provide the `sabnzbd.service` [systemd](Systemd.md) unit, create the [user](Users_and_groups.md) and [user group](Users_and_groups.md#group-management) `sabnzbd`, and use `/var/lib/sabnzbd/sabnzbd.ini` for configuration.

If SABnzbd is started for the first time, the webinterface will present a setup wizard for configuring UI language and a single news server.

Further configuration can be done from within the UI (adding additional servers, setting folder paths etc.) or by editing `sabnzbd.ini`.

### Global usage

[Start/enable](Help/Reading.md#control-of-systemd-units) `sabnzbd.service`.

Add users to the `sabnzbd` [user group](Users_and_groups.md#group-management) to allow read/write access to SABnzbd files.

### Running as a user

Alternatively, [enable](Help/Reading.md#control-of-systemd-units) and [start](Help/Reading.md#control-of-systemd-units) the `sabnzbd@myuser.service` to run SABnzbd under the preferred user.

### Stopping SABnzbd

SABnzbd can be easily shutdown in the web-interface or the [systemd](Systemd.md) `sabnzbd.service` unit.

It is also possible to shutdown a running (remote) SABnzbd client using the provided API:

```
$ curl "http(s)://host:port/sabnzbd/api?mode=shutdown&apikey=API-key"
```

### Accessing the web-interface

After starting SABnzbd, access the web-interface by browsing to <http://127.0.0.1:8080>.

> **Tip:**
> - SABnzbd can only be accessed on the running computer. Change `host = 127.0.0.1` in `/var/lib/sabnzbd/sabnzbd.ini` (or `~/.sabnzbd.ini/sabnzbd.ini` when running as user) to `host = 0.0.0.0` (or the host IP-address) to allow access from another computer.
> - SABnzbd listens on port `8080`. Change `port = 8080` in `/var/lib/sabnzbd/sabnzbd.ini` to the preferred port.

## See also

- [SABnzbd homepage](https://sabnzbd.org/)
- [SABnzbd wiki](https://wiki.sabnzbd.org/)
