---
title: "systemd.netdev(5): [L2TPSession] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.netdev.html#%5BL2TPSession%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Virtual Network Device configuration"
part_of: "systemd.netdev.5.md"
---

# systemd.netdev(5): [L2TPSession] Section Options

The [L2TPSession] section only applies for netdevs of kind `l2tp`, and accepts the following keys:

## `Name=`

Specifies the name of the session. This setting is compulsory.

Added in version 242.

## `SessionId=`

Specifies the session identifier. Takes a number in the range 1…4294967295. The value used must match the `SessionId=` value being used at the peer. This setting is compulsory.

Added in version 242.

## `PeerSessionId=`

Specifies the peer session identifier. Takes a number in the range 1…4294967295. The value used must match the `PeerSessionId=` value being used at the peer. This setting is compulsory.

Added in version 242.

## `Layer2SpecificHeader=`

Specifies the layer 2 specific header type of the session. One of `none` or `default`. Defaults to `default`.

Added in version 242.
