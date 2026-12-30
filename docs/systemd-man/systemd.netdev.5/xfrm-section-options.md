---
title: "systemd.netdev(5): [Xfrm] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.netdev.html#%5BXfrm%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Virtual Network Device configuration"
part_of: "systemd.netdev.5.md"
---

# systemd.netdev(5): [Xfrm] Section Options

The [Xfrm] section accepts the following keys:

## `InterfaceId=`

Sets the ID/key of the xfrm interface which needs to be associated with a SA/policy. Can be decimal or hexadecimal, valid range is 1-0xffffffff. This is mandatory.

Added in version 243.

## `Independent=`

Takes a boolean. If false (the default), the xfrm interface must have an underlying device which can be used for hardware offloading.

Added in version 243.

For more detail information see [Virtual XFRM Interfaces](https://lwn.net/Articles/757391).
