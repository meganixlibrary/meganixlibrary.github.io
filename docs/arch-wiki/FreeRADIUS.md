---
title: "FreeRADIUS"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/FreeRADIUS"
license: "GFDL-1.3-or-later"
categories: ["Servers"]
revision: 876961
updated: "2026-05-28"
---

# FreeRADIUS

[The FreeRADIUS server](https://freeradius.org/) is a daemon for Unix and Unix-like operating systems which allows one to set up a [RADIUS](https://en.wikipedia.org/wiki/RADIUS) protocol server.

## Installation

[Install](Help/Reading.md#installation-of-packages) [freeradius](https://archlinux.org/packages/?name=freeradius).

Create your keys using:

```
# /etc/raddb/certs/bootstrap
```

You may want to investigate the `ca.cnf`, `client.cnf`, and `server.cnf` files to customize properties of the generated certs, or simply create your own certs and keys if you want to sign them with a different CA - by default the bootstrap script generates a new CA to sign the keys.

## Basic usage

[Start](Help/Reading.md#control-of-systemd-units) `freeradius.service`.

## Configuration

The configuration files can be found under `/etc/raddb/`.

## See also

- [Wikipedia:FreeRADIUS](https://en.wikipedia.org/wiki/FreeRADIUS)
- [FreeRADIUS Wiki](https://wiki.freeradius.org/)
- [FreeRADIUS documentation](https://freeradius.org/documentation/)
