---
title: "systemd.network(5): [IPv6AddressLabel] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.network.html#%5BIPv6AddressLabel%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Network configuration"
part_of: "systemd.network.5.md"
---

# systemd.network(5): [IPv6AddressLabel] Section Options

An [IPv6AddressLabel] section accepts the following keys. Specify several [IPv6AddressLabel] sections to configure several address labels. IPv6 address labels are used for address selection. See [RFC 3484](https://tools.ietf.org/html/rfc3484). Precedence is managed by userspace, and only the label itself is stored in the kernel.

## `Label=`

The label for the prefix. Takes an unsigned integer in the range 0…4294967294 (0xfffffffe). 4294967295 (0xffffffff) is reserved. This setting is mandatory.

Added in version 234.

## `Prefix=`

Takes an IPv6 address with a prefix length, separated by a slash `/` character. This setting is mandatory.

Added in version 234.
