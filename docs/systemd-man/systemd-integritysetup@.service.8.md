---
title: "systemd-integritysetup@.service(8)"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-integritysetup@.service.html"
license: "LGPL-2.1-or-later"
summary: "Disk integrity protection logic"
---

# systemd-integritysetup@.service(8)

systemd-integritysetup@.service, systemd-integritysetup — Disk integrity protection logic

`systemd-integritysetup@.service`

`/usr/lib/systemd/systemd-integritysetup`

## Description

`systemd-integritysetup@.service` is a service responsible for setting up integrity protected block devices. It should be instantiated for each device that requires integrity protection.

At early boot and when the system manager configuration is reloaded, entries from [integritytab(5)](integritytab.5.md) are converted into `systemd-integritysetup@.service` units by [systemd-integritysetup-generator(8)](systemd-integritysetup-generator.8.md).

`systemd-integritysetup@.service` calls `systemd-integritysetup`.

## Commands

The following commands are understood by `systemd-integritysetup`:

### `attach volume device [key-file|-] [option(s)|-]`

Create a block device *`volume`* using *`device`*. See [integritytab(5)](integritytab.5.md) and [Kernel dm-integrity](https://docs.kernel.org/admin-guide/device-mapper/dm-integrity.html) documentation for details.

Added in version 250.

### `detach volume`

Detach (destroy) the block device *`volume`*.

Added in version 250.

### `help`

Print short information about command syntax.

Added in version 250.

## See Also

[systemd(1)](systemd.1.md), [integritytab(5)](integritytab.5.md), [systemd-integritysetup-generator(8)](systemd-integritysetup-generator.8.md), [integritysetup(8)](http://linux.die.net/man/8/integritysetup)
