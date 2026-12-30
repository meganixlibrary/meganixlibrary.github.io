---
title: "systemd.netdev(5): [VXCAN] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.netdev.html#%5BVXCAN%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Virtual Network Device configuration"
part_of: "systemd.netdev.5.md"
---

# systemd.netdev(5): [VXCAN] Section Options

The [VXCAN] section only applies for netdevs of kind `vxcan` and accepts the following key:

## `Peer=`

The peer interface name used when creating the netdev. This setting is compulsory.

Added in version 236.
