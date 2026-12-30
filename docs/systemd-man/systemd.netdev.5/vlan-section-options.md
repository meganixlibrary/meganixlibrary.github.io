---
title: "systemd.netdev(5): [VLAN] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.netdev.html#%5BVLAN%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Virtual Network Device configuration"
part_of: "systemd.netdev.5.md"
---

# systemd.netdev(5): [VLAN] Section Options

The [VLAN] section only applies for netdevs of kind `vlan`, and accepts the following key:

## `Id=`

The VLAN ID to use. An integer in the range 0…4094. This setting is compulsory.

Added in version 211.

## `Protocol=`

Allows setting the protocol used for the VLAN interface. Takes `802.1q` or, `802.1ad`, and defaults to unset and kernel's default is used.

Added in version 248.

## `GVRP=`

Takes a boolean. The Generic VLAN Registration Protocol (GVRP) is a protocol that allows automatic learning of VLANs on a network. When unset, the kernel's default will be used.

Added in version 234.

## `MVRP=`

Takes a boolean. Multiple VLAN Registration Protocol (MVRP) formerly known as GARP VLAN Registration Protocol (GVRP) is a standards-based Layer 2 network protocol, for automatic configuration of VLAN information on switches. It was defined in the 802.1ak amendment to 802.1Q-2005. When unset, the kernel's default will be used.

Added in version 234.

## `LooseBinding=`

Takes a boolean. The VLAN loose binding mode, in which only the operational state is passed from the parent to the associated VLANs, but the VLAN device state is not changed. When unset, the kernel's default will be used.

Added in version 234.

## `ReorderHeader=`

Takes a boolean. When enabled, the VLAN reorder header is used and VLAN interfaces behave like physical interfaces. When unset, the kernel's default will be used.

Added in version 234.

## `EgressQOSMaps=`, `IngressQOSMaps=`

Defines a mapping of Linux internal packet priority (`SO_PRIORITY`) to VLAN header PCP field for outgoing and incoming frames, respectively. Takes a whitespace-separated list of integer pairs, where each integer must be in the range 1…4294967294, in the format `from`-`to`, e.g., `21-7 45-5`. Note that `from` must be greater than or equal to `to`. When unset, the kernel's default will be used.

Added in version 248.
