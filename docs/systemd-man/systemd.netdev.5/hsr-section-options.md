---
title: "systemd.netdev(5): [HSR] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.netdev.html#%5BHSR%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Virtual Network Device configuration"
part_of: "systemd.netdev.5.md"
---

# systemd.netdev(5): [HSR] Section Options

The [HSR] section only applies for netdevs of kind `hsr`, and accepts the following keys:

## `Ports=`

Specifies the underlying interfaces. This field is mandatory and must contain exactly two interface names separated by space. This option can be specified multiples times, hence the two cases below have the same result:

```
Ports=eth1 eth2
```

```
Ports=eth1
Ports=eth2
```

All the previous assignments are cleared when an empty string is specified.

Added in version 258.

## `Protocol=`

Specifies the protocol used by the interface. Takes one of `hsr` or `prp`. Defaults to `hsr`.

Both protocols work by sending two copies of every outgoing frame, one for each of the two ports. The destination node receives the two frames and keeps only the first one. If a link fails, only one of the two frames is received. HSR uses a ring topology where the two outgoing frames are sent in opposite directions in the ring. PRP doesn't need a specific topology, but it requires two completely redundant networks attached to the two ports.

Added in version 258.

## `Supervision=`

Specifies the last byte of the destination MAC address of supervision frames. Takes a number between 0 and 255. Defaults to 0. Supervision frames are used by the HSR and the PRP protocols to monitor the integrity of the network and the presence of nodes. The first 5 bytes of the destination MAC are always 01:15:4E:00:01 while the last byte is configurable.

Added in version 258.
