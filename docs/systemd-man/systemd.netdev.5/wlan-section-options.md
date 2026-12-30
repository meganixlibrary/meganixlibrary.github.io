---
title: "systemd.netdev(5): [WLAN] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.netdev.html#%5BWLAN%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Virtual Network Device configuration"
part_of: "systemd.netdev.5.md"
---

# systemd.netdev(5): [WLAN] Section Options

The [WLAN] section only applies to WLAN interfaces, and accepts the following keys:

## `PhysicalDevice=`

Specifies the name or index of the physical WLAN device (e.g. `0` or `phy0`). The list of the physical WLAN devices that exist on the host can be obtained by `iw phy` command. This option is mandatory.

Added in version 251.

## `Type=`

Specifies the type of the interface. Takes one of the `ad-hoc`, `station`, `ap`, `ap-vlan`, `wds`, `monitor`, `mesh-point`, `p2p-client`, `p2p-go`, `p2p-device`, `ocb`, `nan`, `nan-data` and `pd`. This option is mandatory.

Added in version 251.

## `WDS=`

Enables the Wireless Distribution System (WDS) mode on the interface. The mode is also known as the `4 address mode`. Takes a boolean value. Defaults to unset, and the kernel's default will be used.

Added in version 251.
