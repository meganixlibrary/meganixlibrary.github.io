---
title: "systemd.network(5): [DHCPPrefixDelegation] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.network.html#%5BDHCPPrefixDelegation%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Network configuration"
part_of: "systemd.network.5.md"
---

# systemd.network(5): [DHCPPrefixDelegation] Section Options

The [DHCPPrefixDelegation] section configures subnet prefixes of the delegated prefixes acquired by a DHCPv6 client or by a DHCPv4 client through the 6RD option on another interface. The settings in this section are used only when the `DHCPPrefixDelegation=` setting in the [Network] section is enabled.

## `UplinkInterface=`

Specifies the name or the index of the uplink interface, or one of the special values `:self` and `:auto`. When `:self`, the interface itself is considered the uplink interface, and `WithoutRA=solicit` is implied if the setting is not explicitly specified. When `:auto`, the first link which acquired prefixes to be delegated from the DHCPv6 or DHCPv4 server is selected. Defaults to `:auto`.

Added in version 250.

## `SubnetId=`

Configure a specific subnet ID on the interface from a (previously) received prefix delegation. You can either set "auto" (the default) or a specific subnet ID (as defined in [RFC 4291](https://tools.ietf.org/html/rfc4291#section-2.5.4), section 2.5.4), in which case the allowed value is hexadecimal, from 0 to 0x7fffffffffffffff inclusive.

Added in version 246.

## `Announce=`

Takes a boolean. When enabled, and `IPv6SendRA=` in [Network] section is enabled, the delegated prefixes are distributed through the IPv6 Router Advertisement. This setting will be ignored when the `DHCPPrefixDelegation=` setting is enabled on the upstream interface. Defaults to yes.

Added in version 247.

## `Assign=`

Takes a boolean. Specifies whether to add an address from the delegated prefixes which are received from the WAN interface by the DHCPv6 Prefix Delegation. When true (on LAN interface), the EUI-64 algorithm will be used by default to form an interface identifier from the delegated prefixes. See also `Token=` setting below. Defaults to yes.

Added in version 246.

## `Token=`

Specifies an optional address generation mode for assigning an address in each delegated prefix. This accepts the same syntax as `Token=` in the [IPv6AcceptRA] section. If `Assign=` is set to false, then this setting will be ignored. Defaults to unset, which means the EUI-64 algorithm will be used.

Added in version 246.

## `ManageTemporaryAddress=`

As in the [Address] section, but defaults to true.

Added in version 248.

## `RouteMetric=`

The metric of the route to the delegated prefix subnet. Takes an unsigned integer in the range 0…4294967295. When set to 0, the kernel's default value is used. Defaults to 256.

Added in version 249.

## `NetLabel=`

This applies the NetLabel for the addresses received with DHCP, like `NetLabel=` in [Address] section applies it to statically configured addresses. See `NetLabel=` in [Address] section for more details.

Added in version 252.

## `NFTSet=`

This applies the NFT set for the network configuration received with DHCP, like `NFTSet=` in [Address] section applies it to static configuration. See `NFTSet=` in [Address] section for more details. For `address` or `prefix` source types, the type of the element used in the NFT filter must be `ipv6_addr`.

Added in version 255.
