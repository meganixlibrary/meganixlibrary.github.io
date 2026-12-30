---
title: "systemd-clonesetup(8)"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-clonesetup.html"
license: "LGPL-2.1-or-later"
summary: "Set up and tear down dm-clone devices"
---

# systemd-clonesetup(8)

systemd-clonesetup, systemd-clonesetup@.service — Set up and tear down dm-clone devices

`systemd-clonesetup add NAME SOURCE-DEVICE DEST-DEVICE META-DEVICE [OPTIONS]`

`systemd-clonesetup remove NAME`

`systemd-clonesetup@.service`

## Description

`systemd-clonesetup` is used to set up (with `add`) and tear down (with `remove`) dm-clone devices. It is primarily used via `systemd-clonesetup@.service` units generated from `/etc/clonetab` by [systemd-clonesetup-generator(8)](systemd-clonesetup-generator.8.md).

The positional arguments `NAME`, `SOURCE-DEVICE`, `DEST-DEVICE`, `META-DEVICE`, and `OPTIONS` have the same meaning as the fields in [clonetab(5)](clonetab.5.md).

Currently, the supported option in `OPTIONS` is `region-size=`*`BYTES`*, where *`BYTES`* is measured in bytes (standard suffixes like `K`, `M`, `G` are supported).

## See Also

[systemd(1)](systemd.1.md), [clonetab(5)](clonetab.5.md), [systemd-clonesetup-generator(8)](systemd-clonesetup-generator.8.md), [systemd.generator(7)](systemd.generator.7.md), [dmsetup(8)](http://linux.die.net/man/8/dmsetup)
