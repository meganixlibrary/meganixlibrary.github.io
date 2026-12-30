---
title: "systemd-system-update-generator(8)"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-system-update-generator.html"
license: "LGPL-2.1-or-later"
summary: "Generator for redirecting boot to offline update mode"
---

# systemd-system-update-generator(8)

systemd-system-update-generator — Generator for redirecting boot to offline update mode

`/usr/lib/systemd/system-generators/systemd-system-update-generator`

## Description

`systemd-system-update-generator` is a generator that automatically redirects the boot process to `system-update.target`, if `/system-update` or `/etc/system-update` exists. This is required to implement the logic explained in the [systemd.offline-updates(7)](systemd.offline-updates.7.md).

`systemd-system-update-generator` implements [systemd.generator(7)](systemd.generator.7.md).

## See Also

[systemd(1)](systemd.1.md), [systemd.special(7)](systemd.special.7.md)
