---
title: "systemd.netdev(5): [MACsecReceiveChannel] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.netdev.html#%5BMACsecReceiveChannel%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Virtual Network Device configuration"
part_of: "systemd.netdev.5.md"
---

# systemd.netdev(5): [MACsecReceiveChannel] Section Options

The [MACsecReceiveChannel] section only applies for network devices of kind `macsec`, and accepts the following keys:

## `Port=`

Specifies the port to be used for the MACsec receive channel. The port is used to make secure channel identifier (SCI). Takes a value between 1 and 65535. This option is compulsory, and is not set by default.

Added in version 243.

## `MACAddress=`

Specifies the MAC address to be used for the MACsec receive channel. The MAC address used to make secure channel identifier (SCI). This setting is compulsory, and is not set by default.

Added in version 243.
