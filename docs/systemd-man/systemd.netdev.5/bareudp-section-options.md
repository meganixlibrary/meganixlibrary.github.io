---
title: "systemd.netdev(5): [BareUDP] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.netdev.html#%5BBareUDP%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Virtual Network Device configuration"
part_of: "systemd.netdev.5.md"
---

# systemd.netdev(5): [BareUDP] Section Options

The [BareUDP] section only applies for netdevs of kind `bareudp`, and accepts the following keys:

## `DestinationPort=`

Specifies the destination UDP port (in range 1…65535). This is mandatory.

Added in version 247.

## `EtherType=`

Specifies the L3 protocol. Takes one of `ipv4`, `ipv6`, `mpls-uc` or `mpls-mc`. This is mandatory.

Added in version 247.

## `MinSourcePort=`

Specifies the lowest value of the UDP tunnel source port (in range 1…65535). Defaults to unset.

Added in version 257.
