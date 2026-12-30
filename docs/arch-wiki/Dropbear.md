---
title: "Dropbear"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Dropbear"
license: "GFDL-1.3-or-later"
categories: ["Secure Shell", "Servers"]
revision: 872292
updated: "2026-04-27"
---

# Dropbear

> **This article or section is a candidate for merging with [Secure Shell](Secure_Shell.md).** **Notes:** Article is no longer big enough (Discuss in [Talk:Dropbear](https://wiki.archlinux.org/title/Talk:Dropbear))

[Dropbear](https://en.wikipedia.org/wiki/Dropbear_%28software%29) is lightweight SSH server that is commonly run on routers and other low memory devices. It is also often configured to run during the boot process.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [dropbear](https://archlinux.org/packages/?name=dropbear) package.

## Configuration

Dropbear server does not have any configuration file. It is configured with command line options.

[Enable/start](Help/Reading.md#control-of-systemd-units) `dropbear.service`.

### Disable password and root logins

[Edit](Systemd.md#editing-provided-units) the `dropbear.service`. This creates a new [drop-in file](Systemd.md#drop-in-files). Adding content to it will override corresponding sections in main configuration.

Override the command to start Dropbear:

```
[Service]
ExecStart=
ExecStart=/usr/bin/dropbear -F -P /run/dropbear.pid -R -w -s
```

`-R`

Is used to generate hostkeys automatically.

`-F`

Is used to forbid forking into background.

`-w`

Is used to disallow root logins.

`-s`

Is used to disable password logins.

### Set SSH key from GitLab

Change GitLab URL to your own.

```
$ mkdir -p ~/.ssh -m 0700
$ curl -sSLf https://gitlab.com/example.keys >> ~/.ssh/authorized_keys
```
