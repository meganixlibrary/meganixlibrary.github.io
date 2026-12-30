---
title: "systemd.netdev(5): [VXLAN] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.netdev.html#%5BVXLAN%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Virtual Network Device configuration"
part_of: "systemd.netdev.5.md"
---

# systemd.netdev(5): [VXLAN] Section Options

The [VXLAN] section only applies for netdevs of kind `vxlan`, and accepts the following keys:

## `VNI=`

The VXLAN Network Identifier (or VXLAN Segment ID). Takes a number in the range 1…16777215. Ignored if `External=` is set to true.

Added in version 243.

## `Remote=`

Configures destination IP address.

Added in version 233.

## `Local=`

Configures local IP address. It must be an address on the underlying interface of the VXLAN interface, or one of the special values `ipv4_link_local`, `ipv6_link_local`, `dhcp4`, `dhcp6`, and `slaac`. If one of the special values is specified, an address which matches the corresponding type on the underlying interface will be used. Defaults to unset.

Added in version 233.

## `Group=`

Configures VXLAN multicast group IP address. All members of a VXLAN must use the same multicast group address.

Added in version 243.

## `TOS=`

The Type Of Service byte value for a vxlan interface.

Added in version 215.

## `TTL=`

A fixed Time To Live N on Virtual eXtensible Local Area Network packets. Takes `inherit` or a number in the range 0…255. 0 is a special value meaning inherit the inner protocol's TTL value. `inherit` means that it will inherit the outer protocol's TTL value.

Added in version 215.

## `MacLearning=`

Takes a boolean. When true, enables dynamic MAC learning to discover remote MAC addresses.

Added in version 215.

## `FDBAgeingSec=`

The lifetime of Forwarding Database entry learnt by the kernel, in seconds.

Added in version 218.

## `MaximumFDBEntries=`

Configures maximum number of FDB entries.

Added in version 228.

## `ReduceARPProxy=`

Takes a boolean. When true, bridge-connected VXLAN tunnel endpoint answers ARP requests from the local bridge on behalf of remote [Distributed Overlay Virtual Ethernet (DOVE)](https://en.wikipedia.org/wiki/Distributed_Overlay_Virtual_Ethernet) clients. Defaults to false.

Added in version 233.

## `L2MissNotification=`

Takes a boolean. When true, enables netlink LLADDR miss notifications.

Added in version 218.

## `L3MissNotification=`

Takes a boolean. When true, enables netlink IP address miss notifications.

Added in version 218.

## `RouteShortCircuit=`

Takes a boolean. When true, route short circuiting is turned on.

Added in version 218.

## `UDPChecksum=`

Takes a boolean. When true, transmitting UDP checksums when doing VXLAN/IPv4 is turned on.

Added in version 220.

## `UDP6ZeroChecksumTx=`

Takes a boolean. When true, sending zero checksums in VXLAN/IPv6 is turned on.

Added in version 220.

## `UDP6ZeroChecksumRx=`

Takes a boolean. When true, receiving zero checksums in VXLAN/IPv6 is turned on.

Added in version 220.

## `RemoteChecksumTx=`

Takes a boolean. When true, remote transmit checksum offload of VXLAN is turned on.

Added in version 232.

## `RemoteChecksumRx=`

Takes a boolean. When true, remote receive checksum offload in VXLAN is turned on.

Added in version 232.

## `GroupPolicyExtension=`

Takes a boolean. When true, it enables Group Policy VXLAN extension security label mechanism across network peers based on VXLAN. For details about the Group Policy VXLAN, see the [VXLAN Group Policy](https://tools.ietf.org/html/draft-smith-vxlan-group-policy) document. Defaults to false.

Added in version 224.

## `GenericProtocolExtension=`

Takes a boolean. When true, Generic Protocol Extension extends the existing VXLAN protocol to provide protocol typing, OAM, and versioning capabilities. For details about the VXLAN GPE Header, see the [Generic Protocol Extension for VXLAN](https://tools.ietf.org/html/draft-ietf-nvo3-vxlan-gpe-07) document. If destination port is not specified and Generic Protocol Extension is set, the default port of 4790 is used. Defaults to false.

Added in version 243.

## `DestinationPort=`

Configures the default destination UDP port. If the destination port is not specified, the Linux kernel default will be used. Set to 4789 to get the IANA assigned value.

Added in version 229.

## `PortRange=`

Configures the source port range for the VXLAN. The kernel assigns the source UDP port based on the flow to help the receiver to do load balancing. When this option is not set, the normal range of local UDP ports is used.

Added in version 229.

## `FlowLabel=`

Specifies the flow label to use in outgoing packets. The valid range is 0-1048575.

Added in version 234.

## `IPDoNotFragment=`

Allows setting the IPv4 Do not Fragment (DF) bit in outgoing packets, or to inherit its value from the IPv4 inner header. Takes a boolean value, or `inherit`. Set to `inherit` if the encapsulated protocol is IPv6. When unset, the kernel's default will be used.

Added in version 243.

## `Independent=`

Takes a boolean. When true, the vxlan interface is created without any underlying network interface. Defaults to false, which means that a .network file that requests this VXLAN interface using `VXLAN=` is required for the VXLAN to be created.

Added in version 247.

## `External=`

Takes a boolean. When true, the vxlan interface is externally controlled, for example by an EVPN control plane. Defaults to false.

Added in version 258.

## `VNIFilter=`

Takes a boolean. When true, the interface is capable of filtering VNI filtering. Ignored if `External=` is set to false. Defaults to false.

Added in version 258.
