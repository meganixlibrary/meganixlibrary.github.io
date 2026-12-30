---
title: "systemd.netdev(5): [L2TP] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.netdev.html#%5BL2TP%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Virtual Network Device configuration"
part_of: "systemd.netdev.5.md"
---

# systemd.netdev(5): [L2TP] Section Options

The [L2TP] section only applies for netdevs of kind `l2tp`, and accepts the following keys:

## `TunnelId=`

Specifies the tunnel identifier. Takes a number in the range 1…4294967295. The value used must match the `PeerTunnelId=` value being used at the peer. This setting is compulsory.

Added in version 242.

## `PeerTunnelId=`

Specifies the peer tunnel id. Takes a number in the range 1…4294967295. The value used must match the `TunnelId=` value being used at the peer. This setting is compulsory.

Added in version 242.

## `Remote=`

Specifies the IP address of the remote peer. This setting is compulsory.

Added in version 242.

## `Local=`

Specifies the IP address of a local interface. Takes an IP address, or the special values `auto`, `static`, or `dynamic`. Optionally a name of a local interface can be specified after `@`, e.g. `192.168.0.1@eth0` or `auto@eth0`. When an address is specified, then a local or specified interface must have the address, and the remote address must be accessible through the local address. If `auto`, then one of the addresses on a local or specified interface which is accessible to the remote address will be used. Similarly, if `static` or `dynamic` is set, then one of the static or dynamic addresses will be used. Defaults to `auto`.

Added in version 242.

## `EncapsulationType=`

Specifies the encapsulation type of the tunnel. Takes one of `udp` or `ip`.

Added in version 242.

## `UDPSourcePort=`

Specifies the UDP source port to be used for the tunnel. When UDP encapsulation is selected it is mandatory. Ignored when IP encapsulation is selected.

Added in version 242.

## `UDPDestinationPort=`

Specifies destination port. When UDP encapsulation is selected it is mandatory. Ignored when IP encapsulation is selected.

Added in version 245.

## `UDPChecksum=`

Takes a boolean. When true, specifies that UDP checksum is calculated for transmitted packets over IPv4.

Added in version 242.

## `UDP6ChecksumTx=`

Takes a boolean. When true, skip UDP checksum calculation for transmitted packets over IPv6.

Added in version 242.

## `UDP6ChecksumRx=`

Takes a boolean. When true, allows incoming UDP packets over IPv6 with zero checksum field.

Added in version 242.
