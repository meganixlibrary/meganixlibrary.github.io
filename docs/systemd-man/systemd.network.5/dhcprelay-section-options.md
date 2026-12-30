---
title: "systemd.network(5): [DHCPRelay] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.network.html#%5BDHCPRelay%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Network configuration"
part_of: "systemd.network.5.md"
---

# systemd.network(5): [DHCPRelay] Section Options

The [DHCPRelay] section contains per-interface settings for the DHCP relay agent. The settings in this section are only used when `DHCPRelay=` in the [Network] section is configured.

## `AgentAddress=`

Takes an IPv4 address. The specified address is used as the source IP address of packets forwarded to the upstream DHCP server. The address may also be used for the Server Identifier Override sub-option and the Link Selection sub-option in the Relay Agent Information option appended to DHCP messages forwarded to the upstream DHCP server. This setting applies to both upstream and downstream interfaces. Defaults to unset. If unset, a statically configured IPv4 address in the .network file is selected automatically. When multiple static IPv4 addresses are configured, it is recommended to specify this setting explicitly.

Added in version 261.

## `GatewayAddress=`

Takes an IPv4 address. The specified address is set to the `giaddr` field of the DHCP message header when the DHCP message is forwarded to the upstream DHCP server. This is used only when `DHCPRelay=downstream`, and ignored otherwise. Defaults to unset, and the same address specified with `AgentAddress=` will be used.

Added in version 261.

## `CircuitId=`

Specifies the circuit ID of the downstream interface. This is set as the Circuit ID sub-option in the Relay Agent Information option in the forwarded DHCP message. Takes a data type and data separated with a colon (`type:value`). The type takes one of `uint8`, `uint16`, `uint32`, `ipv4address`, `ipv6address`, or `string`. Special characters in the data string may be escaped using [C-style escapes](https://en.wikipedia.org/wiki/Escape_sequences_in_C#Table_of_escape_sequences). This is used only when `DHCPRelay=downstream`, and ignored otherwise. If unset, the name of the interface will be used.

Added in version 261.

## `VirtualSubnetSelection=`

Specifies a unique identifier used by the DHCP server to select the downstream subnet independently of giaddr. This value is used as the Virtual Subnet Selection sub-option in the Relay Agent Information option in the forwarded DHCP message. Takes a value in the same format as `CircuitId=`. This is used only when `DHCPRelay=downstream`, and ignored otherwise. Defaults to unset, and the sub-option is not set.

Added in version 261.

## `ExtraOption=`

Specifies an extra sub-option in the Relay Agent Information option, which is appended to DHCP messages forwarded to the upstream DHCP server. Takes a sub-option code, data type, and data separated with a colon (`code:type:value`). The code is an integer in 1…254. See `CircuitId=` in the above for the acceptable type and data. This setting can be specified multiple times. When an empty string is specified, all previous assignments are cleared. This is used only when `DHCPRelay=downstream`, and ignored otherwise. Defaults to unset, and no extra sub-option will be appended.

Added in version 261.

## `InterfacePriority=`

Specifies the priority of the upstream interface. Takes an integer value. When the host has multiple upstream interfaces, the upstream interface with the highest (largest) priority will be used for forwarding DHCP messages to the upstream DHCP server. When multiple interfaces have the same priority, which interface is used is unspecified. This is used only when `DHCPRelay=upstream`, and ignored otherwise. Defaults to zero.

Added in version 261.
