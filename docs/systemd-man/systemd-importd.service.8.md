---
title: "systemd-importd.service(8)"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-importd.service.html"
license: "LGPL-2.1-or-later"
summary: "VM and container image import and export service"
---

# systemd-importd.service(8)

systemd-importd.service, systemd-importd — VM and container image import and export service

`systemd-importd.service`

`/usr/lib/systemd/systemd-importd`

## Description

`systemd-importd` is a system service that allows importing, exporting and downloading of disk images. It provides the implementation for [importctl(1)](importctl.1.md)'s `pull-raw`, `pull-tar`, `import-raw`, `import-tar`, `import-fs`, `export-raw`, and `export-tar` commands.

See [org.freedesktop.import1(5)](org.freedesktop.import1.5.md) and [org.freedesktop.LogControl1(5)](org.freedesktop.LogControl1.5.md) for a description of the D-Bus API.

## See Also

[systemd(1)](systemd.1.md), [importctl(1)](importctl.1.md), [systemd-machined.service(8)](systemd-machined.service.8.md), [systemd-nspawn(1)](systemd-nspawn.1.md), [org.freedesktop.import1(5)](org.freedesktop.import1.5.md)
