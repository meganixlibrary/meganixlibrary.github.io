---
title: "systemd-portabled.service(8)"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-portabled.service.html"
license: "LGPL-2.1-or-later"
summary: "Portable service manager"
---

# systemd-portabled.service(8)

systemd-portabled.service, systemd-portabled — Portable service manager

`systemd-portabled.service`

`/usr/lib/systemd/systemd-portabled`

## Description

`systemd-portabled` is a system service that may be used to attach, detach and inspect portable service images.

Most of `systemd-portabled`'s functionality is accessible through the [portablectl(1)](portablectl.1.md) command.

See the [Portable Services](https://systemd.io/PORTABLE_SERVICES) page for details about the concepts this service implements.

See [org.freedesktop.portable1(5)](org.freedesktop.portable1.5.md) and [org.freedesktop.LogControl1(5)](org.freedesktop.LogControl1.5.md) for a description of the D-Bus API.

## See Also

[systemd(1)](systemd.1.md), [portablectl(1)](portablectl.1.md), [org.freedesktop.portable1(5)](org.freedesktop.portable1.5.md)
