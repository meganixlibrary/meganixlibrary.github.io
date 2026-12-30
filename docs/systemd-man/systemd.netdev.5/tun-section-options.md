---
title: "systemd.netdev(5): [Tun] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.netdev.html#%5BTun%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Virtual Network Device configuration"
part_of: "systemd.netdev.5.md"
---

# systemd.netdev(5): [Tun] Section Options

The [Tun] section only applies for netdevs of kind `tun`, and accepts the following keys:

## `MultiQueue=`

Takes a boolean. Configures whether to use multiple file descriptors (queues) to parallelize packets sending and receiving. Defaults to `no`.

Added in version 215.

## `PacketInfo=`

Takes a boolean. Configures whether packets should be prepended with four extra bytes (two flag bytes and two protocol bytes). If disabled, it indicates that the packets will be pure IP packets. Defaults to `no`.

Added in version 215.

## `VNetHeader=`

Takes a boolean. Configures IFF_VNET_HDR flag for a tun or tap device. It allows sending and receiving larger Generic Segmentation Offload (GSO) packets. This may increase throughput significantly. Defaults to `no`.

Added in version 223.

## `User=`

User to grant access to the `/dev/net/tun` device. Note that the user must be resolvable during early boot. Using non-system users is deprecated.

Added in version 215.

## `Group=`

Group to grant access to the `/dev/net/tun` device. Note that the group must be resolvable during early boot. Using non-system groups is deprecated.

Added in version 215.

## `KeepCarrier=`

Takes a boolean. If enabled, to make the interface maintain its carrier status, the file descriptor of the interface is kept open. This may be useful to keep the interface in running state, for example while the backing process is temporarily shutdown. Defaults to `no`.

Added in version 252.
