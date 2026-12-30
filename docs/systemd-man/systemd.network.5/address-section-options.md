---
title: "systemd.network(5): [Address] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.network.html#%5BAddress%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Network configuration"
part_of: "systemd.network.5.md"
---

# systemd.network(5): [Address] Section Options

An [Address] section accepts the following keys. Specify several [Address] sections to configure several addresses.

## `Address=`

As in the [Network] section. This setting is mandatory. Each [Address] section can contain one `Address=` setting.

Added in version 211.

## `Peer=`

The peer address in a point-to-point connection. Accepts the same format as the `Address=` setting.

Added in version 216.

## `Broadcast=`

Takes an IPv4 address or boolean value. The address must be in the format described in [inet_pton(3)](https://man7.org/linux/man-pages/man3/inet_pton.3.html). If set to true, then the IPv4 broadcast address will be derived from the `Address=` setting. If set to false, then the broadcast address will not be set. Defaults to true, except for wireguard interfaces, where it defaults to false.

Added in version 211.

## `Label=`

Specifies the label for the IPv4 address. The label must be a 7-bit ASCII string with a length of 1…15 characters. Defaults to unset.

Added in version 211.

## `PreferredLifetime=`

Allows the default "preferred lifetime" of the address to be overridden. Only three settings are accepted: `forever`, `infinity`, which is the default and means that the address never expires, and `0`, which means that the address is considered immediately "expired" and will not be used, unless explicitly requested. A setting of `PreferredLifetime=0` is useful for addresses which are added to be used only by a specific application, which is then configured to use them explicitly.

Added in version 230.

## `Scope=`

The scope of the address, which can be `global` (valid everywhere on the network, even through a gateway), `link` (only valid on this device, will not traverse a gateway) or `host` (only valid within the device itself, e.g. 127.0.0.1) or an integer in the range 0…255. Defaults to `global`. IPv4 only - IPv6 scope is automatically assigned by the kernel and cannot be set manually.

Added in version 235.

## `RouteMetric=`

The metric of the prefix route, which is pointing to the subnet of the configured IP address, taking the configured prefix length into account. Takes an unsigned integer in the range 0…4294967295. When unset or set to 0, the kernel's default value is used. This setting will be ignored when `AddPrefixRoute=` is false.

Added in version 246.

## `HomeAddress=`

Takes a boolean. Designates this address the "home address" as defined in [RFC 6275](https://tools.ietf.org/html/rfc6275). Supported only on IPv6. Defaults to false.

Added in version 232.

## `DuplicateAddressDetection=`

Takes one of `ipv4`, `ipv6`, `both`, or `none`. When `ipv4`, performs IPv4 Address Conflict Detection. See [RFC 5227](https://tools.ietf.org/html/rfc5227). When `ipv6`, performs IPv6 Duplicate Address Detection. See [RFC 4862](https://tools.ietf.org/html/rfc4862). Defaults to `ipv4` for IPv4 link-local addresses (169.254.0.0/16), `ipv6` for IPv6 addresses, and `none` otherwise.

When enabled, regardless implicitly or not, `ARP=` is enabled unless it is explicitly configured.

Added in version 232.

## `ManageTemporaryAddress=`

Takes a boolean. If true the kernel manage temporary addresses created from this one as template on behalf of Privacy Extensions [RFC 3041](https://tools.ietf.org/html/rfc3041). For this to become active, the use_tempaddr sysctl setting has to be set to a value greater than zero. The given address needs to have a prefix length of 64. This flag allows using privacy extensions in a manually configured network, just like if stateless auto-configuration was active. Defaults to false.

Added in version 232.

## `AddPrefixRoute=`

Takes a boolean. When true, the prefix route for the address is automatically added. Defaults to true.

Added in version 245.

## `AutoJoin=`

Takes a boolean. Joining multicast group on ethernet level via `ip maddr` command would not work if we have an Ethernet switch that does IGMP snooping since the switch would not replicate multicast packets on ports that did not have IGMP reports for the multicast addresses. Linux vxlan interfaces created via `ip link add vxlan` or `systemd-networkd`'s netdev kind vxlan have the group option that enables them to do the required join. By extending `ip address` command with option `autojoin` we can get similar functionality for openvswitch (OVS) vxlan interfaces as well as other tunneling mechanisms that need to receive multicast traffic. Defaults to `no`.

Added in version 232.

## `NetLabel=label`

This setting provides a method for integrating static and dynamic network configuration into Linux [NetLabel](https://docs.kernel.org/netlabel/index.html) subsystem rules, used by [Linux Security Modules (LSMs)](https://en.wikipedia.org/wiki/Linux_Security_Modules) for network access control. The label, with suitable LSM rules, can be used to control connectivity of (for example) a service with peers in the local network. At least with SELinux, only the ingress can be controlled but not egress. The benefit of using this setting is that it may be possible to apply interface independent part of NetLabel configuration at very early stage of system boot sequence, at the time when the network interfaces are not available yet, with [netlabelctl(8)](https://man7.org/linux/man-pages/man8/netlabelctl.8.html), and the per-interface configuration with `systemd-networkd` once the interfaces appear later. Currently this feature is only implemented for SELinux.

The option expects a single NetLabel label. The label must conform to lexicographic restrictions of LSM labels. When an interface is configured with IP addresses, the addresses and subnetwork masks will be appended to the [NetLabel Fallback Peer Labeling](https://github.com/SELinuxProject/selinux-notebook/blob/main/src/network_support.md) rules. They will be removed when the interface is deconfigured. Failures to manage the labels will be ignored.

> **Warning:** Once labeling is enabled for network traffic, a lot of LSM access control points in Linux networking stack go from dormant to active. Care should be taken to avoid getting into a situation where for example remote connectivity is broken, when the security policy has not been updated to consider LSM per-packet access controls and no rules would allow any network traffic. Also note that additional configuration with [netlabelctl(8)](https://man7.org/linux/man-pages/man8/netlabelctl.8.html) is needed.

Example:

```
[Address]
NetLabel=system_u:object_r:localnet_peer_t:s0
```

With the example rules applying for interface `eth0`, when the interface is configured with an IPv4 address of 10.0.0.123/8, `systemd-networkd` performs the equivalent of `netlabelctl` operation

```
netlabelctl unlbl add interface eth0 address:10.0.0.0/8 label:system_u:object_r:localnet_peer_t:s0
```

and the reverse operation when the IPv4 address is deconfigured. The configuration can be used with LSM rules; in case of SELinux to allow a SELinux domain to receive data from objects of SELinux `peer` class. For example:

```
type localnet_peer_t;
allow my_server_t localnet_peer_t:peer recv;
```

The effect of the above configuration and rules (in absence of other rules as may be the case) is to only allow `my_server_t` (and nothing else) to receive data from local subnet 10.0.0.0/8 of interface `eth0`.

Added in version 252.

## `NFTSet=source:family:table:set`

This setting provides a method for integrating network configuration into firewall rules with [NFT](https://netfilter.org/projects/nftables/index.html) sets. The benefit of using the setting is that static network configuration (or dynamically obtained network addresses, see similar directives in other sections) can be used in firewall rules with the indirection of NFT set types. For example, access could be granted for hosts in the local subnetwork only. Firewall rules using IP address of an interface are also instantly updated when the network configuration changes, for example via DHCP.

This option expects a whitespace separated list of NFT set definitions. Each definition consists of a colon-separated tuple of source type (one of `address`, `prefix` or `ifindex`), NFT address family (one of `arp`, `bridge`, `inet`, `ip`, `ip6`, or `netdev`), table name and set name. The names of tables and sets must conform to lexicographic restrictions of NFT table names. The type of the element used in the NFT filter must match the type implied by the directive (`address`, `prefix` or `ifindex`) and address type (IPv4 or IPv6) as shown in the table below.

**Table 1. Defined `source type` values**

| Source type | Description | Corresponding NFT type name |
| --- | --- | --- |
| `address` | host IP address | `ipv4_addr` or `ipv6_addr` |
| `prefix` | network prefix | `ipv4_addr` or `ipv6_addr`, with `flags interval` |
| `ifindex` | interface index | `iface_index` |

When an interface is configured with IP addresses, the addresses, subnetwork masks or interface index will be appended to the NFT sets. The information will be removed when the interface is deconfigured. `systemd-networkd` only inserts elements to (or removes from) the sets, so the related NFT rules, tables and sets must be prepared elsewhere in advance. Failures to manage the sets will be ignored.

Example:

```
[Address]
NFTSet=prefix:netdev:filter:eth_ipv4_prefix
```

Corresponding NFT rules:

```
table netdev filter {
        set eth_ipv4_prefix {
                type ipv4_addr
                flags interval
        }
        chain eth_ingress {
                type filter hook ingress device "eth0" priority filter; policy drop;
                ip daddr != @eth_ipv4_prefix drop
                accept
        }
}
```

Added in version 255.
