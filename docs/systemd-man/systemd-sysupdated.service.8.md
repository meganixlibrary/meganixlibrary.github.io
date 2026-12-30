---
title: "systemd-sysupdated.service(8)"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-sysupdated.service.html"
license: "LGPL-2.1-or-later"
summary: "System Update Service"
---

# systemd-sysupdated.service(8)

systemd-sysupdated.service, systemd-sysupdated — System Update Service

`systemd-sysupdated.service`

`/usr/lib/systemd/systemd-sysupdated`

## Experimental

This component is experimental and subject to change without advance notice. It will be stabilized and given a backward-compatibility guarantee in a future release, but may also possibly be removed.

## Description

`systemd-sysupdated` is a system service that allows unprivileged clients to update the system. It works by scanning the system for updateable "targets" (i.e. portable services, sysexts, sysupdate components, etc.) and exposing them on the bus. Each target then has methods that translate directly into invocations of [systemd-sysupdate(8)](systemd-sysupdate.8.md).

See [org.freedesktop.sysupdate1(5)](org.freedesktop.sysupdate1.5.md) and [org.freedesktop.LogControl1(5)](org.freedesktop.LogControl1.5.md) for a description of the D-Bus API.

## See Also

[systemd(1)](systemd.1.md), [systemd-sysupdate(8)](systemd-sysupdate.8.md), [updatectl(1)](updatectl.1.md), [org.freedesktop.sysupdate1(5)](org.freedesktop.sysupdate1.5.md)
