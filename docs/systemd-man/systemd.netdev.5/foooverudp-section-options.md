---
title: "systemd.netdev(5): [FooOverUDP] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.netdev.html#%5BFooOverUDP%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Virtual Network Device configuration"
part_of: "systemd.netdev.5.md"
---

# systemd.netdev(5): [FooOverUDP] Section Options

The [FooOverUDP] section only applies for netdevs of kind `fou` and accepts the following keys:

## `Encapsulation=`

Specifies the encapsulation mechanism used to store networking packets of various protocols inside the UDP packets. Supports the following values: `FooOverUDP` provides the simplest no-frills model of UDP encapsulation, it simply encapsulates packets directly in the UDP payload. `GenericUDPEncapsulation` is a generic and extensible encapsulation, it allows encapsulation of packets for any IP protocol and optional data as part of the encapsulation. For more detailed information see [Generic UDP Encapsulation](https://lwn.net/Articles/615044). Defaults to `FooOverUDP`.

Added in version 240.

## `Port=`

Specifies the port number where the encapsulated packets will arrive. Those packets will be removed and manually fed back into the network stack with the encapsulation removed to be sent to the real destination. This option is mandatory.

Added in version 240.

## `PeerPort=`

Specifies the peer port number. Defaults to unset. Note that when peer port is set `Peer=` address is mandatory.

Added in version 243.

## `Protocol=`

The `Protocol=` specifies the protocol number of the packets arriving at the UDP port. When `Encapsulation=FooOverUDP`, this field is mandatory and is not set by default. Takes an IP protocol name such as `gre` or `ipip`, or an integer within the range 1…255. When `Encapsulation=GenericUDPEncapsulation`, this must not be specified.

Added in version 240.

## `Peer=`

Configures peer IP address. Note that when peer address is set `PeerPort=` is mandatory.

Added in version 243.

## `Local=`

Configures local IP address.

Added in version 243.
