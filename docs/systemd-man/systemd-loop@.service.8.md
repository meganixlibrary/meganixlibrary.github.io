---
title: "systemd-loop@.service(8)"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-loop@.service.html"
license: "LGPL-2.1-or-later"
summary: "Attach a loopback block device"
---

# systemd-loop@.service(8)

systemd-loop@.service — Attach a loopback block device

`systemd-loop@path.service`

## Description

`systemd-loop@.service` is a template service that may be used to automatically attach a loopback block device at boot (or later). Its instance string may reference an (escaped) file system path pointing to a disk image to attach as loopback block device. Use [systemd-escape(1)](systemd-escape.1.md)'s `--path` to properly escape a file system path.

This unit invokes `systemd-dissect --attach --quiet --loop-ref-auto` on the specified files, see [systemd-dissect(1)](systemd-dissect.1.md) for details.

## See Also

[systemd(1)](systemd.1.md), [systemd-dissect(1)](systemd-dissect.1.md), [systemd-import-generator(8)](systemd-import-generator.8.md)
