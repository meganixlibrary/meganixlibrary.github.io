---
title: "systemd-localed.service(8)"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-localed.service.html"
license: "LGPL-2.1-or-later"
summary: "Locale bus mechanism"
---

# systemd-localed.service(8)

systemd-localed.service, systemd-localed — Locale bus mechanism

`systemd-localed.service`

`/usr/lib/systemd/systemd-localed`

## Description

`systemd-localed.service` is a system service that may be used as mechanism to change the system locale settings, as well as the console key mapping and default X11 key mapping. `systemd-localed` is automatically activated on request and terminates itself when it is unused.

The tool [localectl(1)](https://man7.org/linux/man-pages/man1/localectl.1.html) is a command line client to this service.

See [org.freedesktop.locale1(5)](org.freedesktop.locale1.5.md) and [org.freedesktop.LogControl1(5)](org.freedesktop.LogControl1.5.md) for a description of the D-Bus API.

## See Also

[systemd(1)](systemd.1.md), [locale.conf(5)](https://man7.org/linux/man-pages/man5/locale.conf.5.html), [vconsole.conf(5)](vconsole.conf.5.md), [localectl(1)](https://man7.org/linux/man-pages/man1/localectl.1.html), [loadkeys(1)](https://www.mankier.com/1/loadkeys), [org.freedesktop.locale1(5)](org.freedesktop.locale1.5.md)
