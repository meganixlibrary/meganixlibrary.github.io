---
title: "systemd.network(5): [IPv6PREF64Prefix] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.network.html#%5BIPv6PREF64Prefix%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Network configuration"
part_of: "systemd.network.5.md"
---

# systemd.network(5): [IPv6PREF64Prefix] Section Options

One or more [IPv6PREF64Prefix] sections contain the IPv6 PREF64 (or NAT64) prefixes that are announced via Router Advertisements. See [RFC 8781](https://tools.ietf.org/html/rfc8781) for further details.

## `Prefix=`

The IPv6 PREF64 (or NAT64) prefix that is to be distributed to hosts. The setting holds an IPv6 prefix that should be set up for NAT64 translation (PLAT) to allow 464XLAT on the network segment. Use multiple [IPv6PREF64Prefix] sections to configure multiple IPv6 prefixes since prefix lifetime may differ from one prefix to another. The prefix is an address with a prefix length, separated by a slash `/` character. Valid NAT64 prefix length are 96, 64, 56, 48, 40, and 32 bits.

Added in version 255.

## `LifetimeSec=`

Lifetime for the prefix measured in seconds. Should be greater than or equal to `RouterLifetimeSec=`. `LifetimeSec=` defaults to 1800 seconds.

Added in version 255.
