---
title: "systemd.network(5): [LLDP] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.network.html#%5BLLDP%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Network configuration"
part_of: "systemd.network.5.md"
---

# systemd.network(5): [LLDP] Section Options

The [LLDP] section manages the Link Layer Discovery Protocol (LLDP) and accepts the following keys:

## `MUDURL=`

When configured, the specified Manufacturer Usage Descriptions (MUD) URL will be sent in LLDP packets. The syntax and semantics are the same as for `MUDURL=` in the [DHCPv4] section described above.

The MUD URLs received via LLDP packets are saved and can be read using the `sd_lldp_neighbor_get_mud_url()` function.

Added in version 246.
