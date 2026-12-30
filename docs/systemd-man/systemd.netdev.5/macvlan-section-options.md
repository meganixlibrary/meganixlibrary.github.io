---
title: "systemd.netdev(5): [MACVLAN] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.netdev.html#%5BMACVLAN%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Virtual Network Device configuration"
part_of: "systemd.netdev.5.md"
---

# systemd.netdev(5): [MACVLAN] Section Options

The [MACVLAN] section only applies for netdevs of kind `macvlan`, and accepts the following key:

## `Mode=`

The MACVLAN mode to use. The supported options are `private`, `vepa`, `bridge`, `passthru`, and `source`.

Added in version 211.

## `SourceMACAddress=`

A whitespace-separated list of remote hardware addresses allowed on the MACVLAN. This option only has an effect in source mode. Use full colon-, hyphen- or dot-delimited hexadecimal. This option may appear more than once, in which case the lists are merged. If the empty string is assigned to this option, the list of hardware addresses defined prior to this is reset. Defaults to unset.

Added in version 246.

## `BroadcastMulticastQueueLength=`

Specifies the length of the receive queue for broadcast/multicast packets. An unsigned integer in the range 0…4294967294. Defaults to unset.

Added in version 248.

## `BroadcastQueueThreshold=`

Controls the threshold for broadcast queueing of the macvlan device. Takes the special value `no`, or an integer in the range 0…2147483647. When `no` is specified, the broadcast queueing is disabled altogether. When an integer is specified, a multicast address will be queued as broadcast if the number of devices using the macvlan is greater than the given value. Defaults to unset, and the kernel default will be used.

Added in version 256.
