---
title: "systemd.network(5): [SR-IOV] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.network.html#%5BSR-IOV%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Network configuration"
part_of: "systemd.network.5.md"
---

# systemd.network(5): [SR-IOV] Section Options

SR-IOV provides the ability to partition a single physical PCI resource into virtual PCI functions which can then be e.g. injected into a VM. In the case of network VFs, SR-IOV reduces latency and CPU utilisation for north-south network traffic (that is, traffic with endpoints outside the host machine), by allowing traffic to bypass the host machine’s network stack.

The presence of an [SR-IOV] section in a .link file will cause the creation and configuration of the specified virtual function. Within a .network file, the specified virtual function will be configured, but must already exist. Specify several [SR-IOV] sections to configure several SR-IOVs.

The [SR-IOV] section accepts the following keys.

## `VirtualFunction=`

Specifies a Virtual Function (VF), lightweight PCIe function designed solely to move data in and out. Takes an integer in the range 0…2147483646. This option is compulsory.

Added in version 251.

## `VLANId=`

Specifies VLAN ID of the virtual function. Takes an integer in the range 1…4095.

Added in version 251.

## `QualityOfService=`

Specifies quality of service of the virtual function. Takes an integer in the range 1…4294967294.

Added in version 251.

## `VLANProtocol=`

Specifies VLAN protocol of the virtual function. Takes `802.1Q` or `802.1ad`.

Added in version 251.

## `MACSpoofCheck=`

Takes a boolean. Controls the MAC spoof checking. When unset, the kernel's default will be used.

Added in version 251.

## `QueryReceiveSideScaling=`

Takes a boolean. Toggle the ability of querying the receive side scaling (RSS) configuration of the virtual function (VF). The VF RSS information like RSS hash key may be considered sensitive on some devices where this information is shared between VF and the physical function (PF). When unset, the kernel's default will be used.

Added in version 251.

## `Trust=`

Takes a boolean. Allows one to set trust mode of the virtual function (VF). When set, VF users can set a specific feature which may impact security and/or performance. When unset, the kernel's default will be used.

Added in version 251.

## `LinkState=`

Allows one to set the link state of the virtual function (VF). Takes a boolean or a special value `auto`. Setting to `auto` means a reflection of the physical function (PF) link state, `yes` lets the VF to communicate with other VFs on this host even if the PF link state is down, `no` causes the hardware to drop any packets sent by the VF. When unset, the kernel's default will be used.

Added in version 251.

## `MACAddress=`

Specifies the MAC address for the virtual function.

Added in version 251.
