---
title: "systemd.netdev(5): [NetDev] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.netdev.html#%5BNetDev%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Virtual Network Device configuration"
part_of: "systemd.netdev.5.md"
---

# systemd.netdev(5): [NetDev] Section Options

The [NetDev] section accepts the following keys:

## `Description=`

A free-form description of the netdev.

Added in version 215.

## `Name=`

The interface name used when creating the netdev. This setting is compulsory.

Added in version 211.

## `Kind=`

The netdev kind. This setting is compulsory. See the `Supported netdev kinds` section for the valid keys.

Added in version 211.

## `MTUBytes=`

The maximum transmission unit in bytes to set for the device. The usual suffixes K, M, G are supported and are understood to the base of 1024. For `tun` or `tap` devices, `MTUBytes=` setting is not currently supported in [NetDev] section. Please specify it in [Link] section of corresponding [systemd.network(5)](../systemd.network.5.md) files.

Added in version 215.

## `MACAddress=`

Specifies the MAC address to use for the device, or takes the special value `none`. When `none`, `systemd-networkd` does not request the MAC address for the device, and the kernel will assign a random MAC address. For `tun`, `tap`, or `l2tp` devices, the `MACAddress=` setting in the [NetDev] section is not supported and will be ignored. Please specify it in the [Link] section of the corresponding [systemd.network(5)](../systemd.network.5.md) file. If this option is not set, `vlan` device inherits the MAC address of the master interface. For other kind of netdevs, if this option is not set, then the MAC address is generated based on the interface name and the [machine-id(5)](../machine-id.5.md).

Note, even if `none` is specified, `systemd-udevd` will assign the persistent MAC address for the device, as `99-default.link` has `MACAddressPolicy=persistent`. So, it is also necessary to create a custom .link file for the device, if the MAC address assignment is not desired.

Added in version 215.
