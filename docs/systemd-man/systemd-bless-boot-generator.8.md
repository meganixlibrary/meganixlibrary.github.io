---
title: "systemd-bless-boot-generator(8)"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-bless-boot-generator.html"
license: "LGPL-2.1-or-later"
summary: "Pull systemd-bless-boot.service into the initial boot transaction when boot counting is in effect"
---

# systemd-bless-boot-generator(8)

systemd-bless-boot-generator — Pull `systemd-bless-boot.service` into the initial boot transaction when boot counting is in effect

`/usr/lib/systemd/system-generators/systemd-bless-boot-generator`

## Description

`systemd-bless-boot-generator` is a generator that pulls `systemd-bless-boot.service` into the initial boot transaction when boot counting, as implemented by [systemd-boot(7)](systemd-boot.7.md), is enabled.

`systemd-bless-boot-generator` implements [systemd.generator(7)](systemd.generator.7.md).

## See Also

[systemd(1)](systemd.1.md), [systemd-bless-boot.service(8)](systemd-bless-boot.service.8.md), [systemd-boot(7)](systemd-boot.7.md)
