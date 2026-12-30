---
title: "systemd-environment-d-generator(8)"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-environment-d-generator.html"
license: "LGPL-2.1-or-later"
summary: "Load variables specified by environment.d"
---

# systemd-environment-d-generator(8)

systemd-environment-d-generator, 30-systemd-environment-d-generator — Load variables specified by `environment.d`

`/usr/lib/systemd/user-environment-generators/30-systemd-environment-d-generator`

## Description

`systemd-environment-d-generator` is a [systemd.environment-generator(7)](systemd.environment-generator.7.md) that reads environment configuration specified by [environment.d(5)](environment.d.5.md) configuration files and passes it to the [systemd(1)](systemd.1.md) user manager instance.

## See Also

[systemd(1)](systemd.1.md), [systemctl(1)](systemctl.1.md), [systemd.environment-generator(7)](systemd.environment-generator.7.md), [systemd.generator(7)](systemd.generator.7.md)
