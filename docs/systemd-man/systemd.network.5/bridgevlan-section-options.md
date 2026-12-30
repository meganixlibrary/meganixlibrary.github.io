---
title: "systemd.network(5): [BridgeVLAN] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.network.html#%5BBridgeVLAN%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Network configuration"
part_of: "systemd.network.5.md"
---

# systemd.network(5): [BridgeVLAN] Section Options

The [BridgeVLAN] section manages the VLAN ID configuration of a bridge master or enslaved device. To make the settings in this section take an effect, `VLANFiltering=` option has to be enabled on the bridge master, see the [Bridge] section in [systemd.netdev(5)](../systemd.netdev.5.md), and each enslaved device needs to define the relevant VLAN IDs in its own [BridgeVLAN] section, which it has in common with the bridge master. All assigned VLAN IDs on the interface that are not configured in the .network file will be removed. If VLAN IDs on an interface need to be managed by other tools, then the settings in this section cannot be used in the matching .network file and `VLANFiltering=` needs to be disabled on the bridge master.

## `VLAN=`

The VLAN ID allowed on the port. This can be either a single ID or a range M-N. Takes an integer in the range 1…4094. This setting can be specified multiple times. If an empty string is assigned, then the all previous assignments are cleared.

Added in version 231.

## `EgressUntagged=`

The VLAN ID specified here will be used to untag frames on egress. Configuring `EgressUntagged=` implicates the use of `VLAN=` above and will enable the VLAN ID for ingress as well. This can be either a single ID or a range M-N. This setting can be specified multiple times. If an empty string is assigned, then the all previous assignments are cleared.

Added in version 231.

## `PVID=`

The port VLAN ID specified here is assigned to all untagged frames at ingress. Takes an VLAN ID or negative boolean value (e.g. `no`). When false, the currently assigned port VLAN ID will be dropped. Configuring `PVID=` implicates the use of `VLAN=` setting in the above and will enable the VLAN ID for ingress as well. Defaults to unset, and will keep the assigned port VLAN ID if exists.

Added in version 231.
