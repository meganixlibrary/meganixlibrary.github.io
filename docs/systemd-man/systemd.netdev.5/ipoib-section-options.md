---
title: "systemd.netdev(5): [IPoIB] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.netdev.html#%5BIPoIB%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Virtual Network Device configuration"
part_of: "systemd.netdev.5.md"
---

# systemd.netdev(5): [IPoIB] Section Options

The [IPoIB] section only applies for netdevs of kind `ipoib` and accepts the following keys:

## `PartitionKey=`

Takes an integer in the range 1…0xffff, except for 0x8000. Defaults to unset, and the kernel's default is used.

Added in version 250.

## `Mode=`

Takes one of the special values `datagram` or `connected`. Defaults to unset, and the kernel's default is used.

When `datagram`, the Infiniband unreliable datagram (UD) transport is used, and so the interface MTU is equal to the IB L2 MTU minus the IPoIB encapsulation header (4 bytes). For example, in a typical IB fabric with a 2K MTU, the IPoIB MTU will be 2048 - 4 = 2044 bytes.

When `connected`, the Infiniband reliable connected (RC) transport is used. Connected mode takes advantage of the connected nature of the IB transport and allows an MTU up to the maximal IP packet size of 64K, which reduces the number of IP packets needed for handling large UDP datagrams, TCP segments, etc and increases the performance for large messages.

Added in version 250.

## `IgnoreUserspaceMulticastGroups=`

Takes a boolean value. When true, the kernel ignores multicast groups handled by userspace. Defaults to unset, and the kernel's default is used.

Added in version 250.
