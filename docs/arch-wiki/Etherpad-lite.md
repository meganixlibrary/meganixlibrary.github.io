---
title: "Etherpad-lite"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Etherpad-lite"
license: "GFDL-1.3-or-later"
categories: ["Web applications"]
revision: 788020
updated: "2023-09-18"
---

# Etherpad-lite

**Related articles**

- [Gobby](Gobby.md)

[Etherpad-Lite](https://etherpad.org) or just Etherpad, is a collaborative, multi-user web-editor based on [Node.js](Node.js.md) with the ability to import/export various office file formats.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [etherpad-lite](https://aur.archlinux.org/packages/etherpad-lite/) (AUR) package.

## Configuration

### Database

For testing purposes, the default database backend for Etherpad is the file-based DirtyDB. With that, you can run and test Etherpad-Lite without any further configuration.

If you want to use [MySQL](MySQL.md), [PostgreSQL](PostgreSQL.md) or [SQLite](SQLite.md), you can adjust those settings in the settings.json file. Further, you can set a password for the administrator interface on <http://localhost:9001/admin>, change port and listening address, etc.

At least, do not forget to set a sessionkey, e.g. generate with [pwgen](https://archlinux.org/packages/?name=pwgen) and `pwgen --symbols 10 1` and write it down to `/etc/etherpad-lite/SESSIONKEY.txt`.

Your Etherpad installation can be extended with plugins listed at the administrator interface.

### Address

the default IP is `0.0.0.0`, change it to 127.0.0.1 as assumed later.

`/etc/etherpad-lite/settings.json`
```
  // IP and port which etherpad should bind at
  "ip": "127.0.0.1",
  "port" : 9001,
```

## Starting

[Enable](Help/Reading.md#control-of-systemd-units) the `etherpad-lite.service` unit. You can then access Etherpad-Lite on [`http://127.0.0.1:9001`](http://127.0.0.1:9001) or directly access a pad on [`http://127.0.0.1:9001/p/padname`](http://127.0.0.1:9001/p/padname)

## Known issues

### Crashes on some Pads

<https://github.com/ether/etherpad-lite/issues/2516#issuecomment-79659984>

## See also

- [Official Etherpad website](https://etherpad.org)
- [Development page on GitHub](https://github.com/ether/etherpad-lite)
