---
title: "systemd.network(5): [Neighbor] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.network.html#%5BNeighbor%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Network configuration"
part_of: "systemd.network.5.md"
---

# systemd.network(5): [Neighbor] Section Options

A [Neighbor] section accepts the following keys. The neighbor section adds a permanent, static entry to the neighbor table (IPv6) or ARP table (IPv4) for the given hardware address on the links matched for the network. Specify several [Neighbor] sections to configure several static neighbors.

## `Address=`

The IP address of the neighbor.

Added in version 240.

## `LinkLayerAddress=`

The link layer address (MAC address or IP address) of the neighbor.

Added in version 243.
