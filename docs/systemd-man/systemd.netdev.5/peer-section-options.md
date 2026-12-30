---
title: "systemd.netdev(5): [Peer] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.netdev.html#%5BPeer%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Virtual Network Device configuration"
part_of: "systemd.netdev.5.md"
---

# systemd.netdev(5): [Peer] Section Options

The [Peer] section only applies for netdevs of kind `veth` and accepts the following keys:

## `Name=`

The interface name used when creating the netdev. This setting is compulsory.

Added in version 215.

## `MACAddress=`

The peer MACAddress, if not set, it is generated in the same way as the MAC address of the main interface.

Added in version 215.
