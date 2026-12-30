---
title: "systemd-clonesetup-generator(8)"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-clonesetup-generator.html"
license: "LGPL-2.1-or-later"
summary: "Unit generator for /etc/clonetab"
---

# systemd-clonesetup-generator(8)

systemd-clonesetup-generator — Unit generator for `/etc/clonetab`

`/usr/lib/systemd/system-generators/systemd-clonesetup-generator`

## Description

`systemd-clonesetup-generator` is a generator that translates `/etc/clonetab` into native systemd units early at boot and when configuration of the system manager is reloaded. This will create [systemd-clonesetup@.service(8)](systemd-clonesetup.8.md) units as necessary.

`systemd-clonesetup-generator` implements [systemd.generator(7)](systemd.generator.7.md).

## See Also

[systemd(1)](systemd.1.md), [clonetab(5)](clonetab.5.md), [systemd-clonesetup@.service(8)](systemd-clonesetup.8.md), [dmsetup(8)](http://linux.die.net/man/8/dmsetup)
