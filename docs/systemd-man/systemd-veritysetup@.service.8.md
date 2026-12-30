---
title: "systemd-veritysetup@.service(8)"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-veritysetup@.service.html"
license: "LGPL-2.1-or-later"
summary: "Disk verity protection logic"
---

# systemd-veritysetup@.service(8)

systemd-veritysetup@.service, systemd-veritysetup — Disk verity protection logic

`systemd-veritysetup@.service`

`/usr/lib/systemd/systemd-veritysetup`

## Description

`systemd-veritysetup@.service` is a service responsible for setting up verity protection block devices. It should be instantiated for each device that requires verity protection.

At early boot and when the system manager configuration is reloaded kernel command line configuration for verity protected block devices is translated into `systemd-veritysetup@.service` units by [systemd-veritysetup-generator(8)](systemd-veritysetup-generator.8.md).

`systemd-veritysetup@.service` calls `systemd-veritysetup`.

## Commands

The following commands are understood by `systemd-veritysetup`:

### `attach volume datadevice hashdevice roothash [option...]`

Create a block device *`volume`* using *`datadevice`* and *`hashdevice`* as the backing devices. *`roothash`* forms the root of the tree of hashes stored on *`hashdevice`*. See [Kernel dm-verity](https://docs.kernel.org/admin-guide/device-mapper/verity.html) documentation for details.

Added in version 250.

### `detach volume`

Detach (destroy) the block device *`volume`*.

Added in version 250.

### `help`

Print short information about command syntax.

Added in version 250.

## See Also

[systemd(1)](systemd.1.md), [systemd-veritysetup-generator(8)](systemd-veritysetup-generator.8.md), [veritysetup(8)](https://man7.org/linux/man-pages/man8/veritysetup.8.html)
