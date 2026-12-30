---
title: "systemd-integritysetup-generator(8)"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-integritysetup-generator.html"
license: "LGPL-2.1-or-later"
summary: "Unit generator for integrity protected block devices"
---

# systemd-integritysetup-generator(8)

systemd-integritysetup-generator — Unit generator for integrity protected block devices

`/usr/lib/systemd/system-generators/systemd-integritysetup-generator`

## Description

`systemd-integritysetup-generator` is a generator that translates `/etc/integritytab` entries into native systemd units early at boot. This will create [systemd-integritysetup@.service(8)](systemd-integritysetup@.service.8.md) units as necessary.

`systemd-integritysetup-generator` implements [systemd.generator(7)](systemd.generator.7.md).

## See Also

[systemd(1)](systemd.1.md), [systemd-integritysetup@.service(8)](systemd-integritysetup@.service.8.md), [integritysetup(8)](http://linux.die.net/man/8/integritysetup)
