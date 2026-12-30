---
title: "systemd.netdev(5): [GENEVE] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.netdev.html#%5BGENEVE%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Virtual Network Device configuration"
part_of: "systemd.netdev.5.md"
---

# systemd.netdev(5): [GENEVE] Section Options

The [GENEVE] section only applies for netdevs of kind `geneve`, and accepts the following keys:

## `Id=`

Specifies the Virtual Network Identifier (VNI) to use, a number between 0 and 16777215. This field is mandatory.

Added in version 234.

## `Remote=`

Specifies the unicast destination IP address to use in outgoing packets.

Added in version 234.

## `TOS=`

Specifies the TOS value to use in outgoing packets. Takes a number between 1 and 255.

Added in version 234.

## `TTL=`

Accepts the same values as in the [VXLAN] section, except that when unset or set to 0, the kernel's default will be used, meaning that packet TTL will be set from `/proc/sys/net/ipv4/ip_default_ttl`.

Added in version 234.

## `UDPChecksum=`

Takes a boolean. When true, specifies that UDP checksum is calculated for transmitted packets over IPv4.

Added in version 234.

## `UDP6ZeroChecksumTx=`

Takes a boolean. When true, skip UDP checksum calculation for transmitted packets over IPv6.

Added in version 234.

## `UDP6ZeroChecksumRx=`

Takes a boolean. When true, allows incoming UDP packets over IPv6 with zero checksum field.

Added in version 234.

## `DestinationPort=`

Specifies destination port. Defaults to 6081. If not set or assigned the empty string, the default port of 6081 is used.

Added in version 234.

## `FlowLabel=`

Specifies the flow label to use in outgoing packets.

Added in version 234.

## `IPDoNotFragment=`

Accepts the same key as in [VXLAN] section.

Added in version 243.

## `InheritInnerProtocol=`

Takes a boolean. When true, inner Layer 3 protocol is set as Protocol Type in the GENEVE header instead of Ethernet. Defaults to false.

Added in version 254.
