---
title: "systemd.netdev(5): [IPVLAN] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.netdev.html#%5BIPVLAN%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Virtual Network Device configuration"
part_of: "systemd.netdev.5.md"
---

# systemd.netdev(5): [IPVLAN] Section Options

The [IPVLAN] section only applies for netdevs of kind `ipvlan`, and accepts the following key:

## `Mode=`

The IPVLAN mode to use. The supported options are `L2`,`L3` and `L3S`.

Added in version 219.

## `Flags=`

The IPVLAN flags to use. The supported options are `bridge`,`private` and `vepa`.

Added in version 237.
