---
title: "systemd.netdev(5): [VRF] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.netdev.html#%5BVRF%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Virtual Network Device configuration"
part_of: "systemd.netdev.5.md"
---

# systemd.netdev(5): [VRF] Section Options

The [VRF] section only applies for netdevs of kind `vrf` and accepts the following key:

## `Table=`

The routing table identifier. Takes a route table name or number. Route table names may be predefined or configured with `RouteTable=` in [networkd.conf(5)](../networkd.conf.5.md). This setting is compulsory.

Added in version 243.
