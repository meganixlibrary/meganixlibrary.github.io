---
title: "systemd.netdev(5): [MACsec] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.netdev.html#%5BMACsec%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Virtual Network Device configuration"
part_of: "systemd.netdev.5.md"
---

# systemd.netdev(5): [MACsec] Section Options

The [MACsec] section only applies for network devices of kind `macsec`, and accepts the following keys:

## `Port=`

Specifies the port to be used for the MACsec transmit channel. The port is used to make secure channel identifier (SCI). Takes a value between 1 and 65535. Defaults to unset.

Added in version 243.

## `Encrypt=`

Takes a boolean. When true, enable encryption. Defaults to unset.

Added in version 243.
