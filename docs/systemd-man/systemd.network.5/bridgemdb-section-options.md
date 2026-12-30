---
title: "systemd.network(5): [BridgeMDB] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.network.html#%5BBridgeMDB%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Network configuration"
part_of: "systemd.network.5.md"
---

# systemd.network(5): [BridgeMDB] Section Options

The [BridgeMDB] section manages the multicast membership entries forwarding database table of a port and accepts the following keys. Specify several [BridgeMDB] sections to configure several permanent multicast membership entries.

## `MulticastGroupAddress=`

Specifies the IPv4, IPv6, or L2 MAC multicast group address to add. This setting is mandatory.

Added in version 247.

## `VLANId=`

The VLAN ID for the new entry. Valid ranges are 0 (no VLAN) to 4094. Optional, defaults to 0.

Added in version 247.
