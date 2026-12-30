---
title: "systemd.network(5): [DHCPv6] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.network.html#%5BDHCPv6%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Network configuration"
part_of: "systemd.network.5.md"
---

# systemd.network(5): [DHCPv6] Section Options

The [DHCPv6] section configures the DHCPv6 client, if it is enabled with the `DHCP=` setting described above, or invoked by the IPv6 Router Advertisement:

## `MUDURL=`, `IAID=`, `DUIDType=`, `DUIDRawData=`, `RequestOptions=`

As in the [DHCPv4] section.

Added in version 246.

## `SendOption=`

As in the [DHCPv4] section, however because DHCPv6 uses 16-bit fields to store option numbers, the option number is an integer in the range 1…65536.

Added in version 246.

## `SendVendorOption=`

Send an arbitrary vendor option in the DHCPv6 request. Takes an enterprise identifier, DHCP option number, data type, and data separated with a colon (`enterprise identifier:option:type:value`). Enterprise identifier is an unsigned integer in the range 1…4294967294. The option number must be an integer in the range 1…254. Data type takes one of `uint8`, `uint16`, `uint32`, `ipv4address`, `ipv6address`, or `string`. Special characters in the data string may be escaped using [C-style escapes](https://en.wikipedia.org/wiki/Escape_sequences_in_C#Table_of_escape_sequences). This setting can be specified multiple times. If an empty string is specified, then all options specified earlier are cleared. Defaults to unset.

Added in version 246.

## `UserClass=`

A DHCPv6 client can use User Class option to identify the type or category of user or applications it represents. The information contained in this option is a string that represents the user class of which the client is a member. Each class sets an identifying string of information to be used by the DHCP service to classify clients. Special characters in the data string may be escaped using [C-style escapes](https://en.wikipedia.org/wiki/Escape_sequences_in_C#Table_of_escape_sequences). This setting can be specified multiple times. If an empty string is specified, then all options specified earlier are cleared. Takes a whitespace-separated list of strings. Note that currently `NUL` bytes are not allowed.

Added in version 246.

## `VendorClass=`

A DHCPv6 client can use VendorClass option to identify the vendor that manufactured the hardware on which the client is running. The information contained in the data area of this option is contained in one or more opaque fields that identify details of the hardware configuration. Takes a whitespace-separated list of strings.

Added in version 246.

## `PrefixDelegationHint=`

Takes an IPv6 address with prefix length in the same format as the `Address=` in the [Network] section. The DHCPv6 client will include a prefix hint in the DHCPv6 solicitation sent to the server. The prefix length must be in the range 1…128. Defaults to unset.

Added in version 244.

## `UnassignedSubnetPolicy=`

Takes `none` or one of the reject types: `unreachable`, `prohibit`, `blackhole`, or `throw`. If a reject type is specified, the reject route corresponding to the delegated prefix will be configured. For example, when `unreachable`,

```
unreachable 2001:db8::/56 dev lo proto dhcp metric 1024 pref medium
```

will be configured. See [RFC 7084](https://datatracker.ietf.org/doc/html/rfc7084). If `none` is specified, such route will not be configured. This may be useful when custom firewall rules that handle packets for unassigned subnets will be configured. Defaults to `unreachable`.

Added in version 257.

## `RouteTable=num`

The table identifier for routes installed by the DHCPv6 client, e.g. unreachable routes for delegated prefixes. Takes one of the predefined names `default`, `main`, and `local`, names defined in `RouteTable=` in [networkd.conf(5)](../networkd.conf.5.md), or a number between 1…4294967295.

When used in combination with `VRF=`, the VRF's routing table is used when this parameter is not specified.

Added in version 261.

## `RapidCommit=`

Takes a boolean. The DHCPv6 client can obtain configuration parameters from a DHCPv6 server through a rapid two-message exchange (solicit and reply). When the rapid commit option is set by both the DHCPv6 client and the DHCPv6 server, the two-message exchange is used. Otherwise, the four-message exchange (solicit, advertise, request, and reply) is used. The two-message exchange provides faster client configuration. See [RFC 3315](https://tools.ietf.org/html/rfc3315#section-17.2.1) for details. Defaults to true, and the two-message exchange will be used if the server support it.

Added in version 252.

## `SendHostname=`

When true (the default), the machine's hostname (or the value specified with `Hostname=`, described below) will be sent to the DHCPv6 server. Note that the hostname must consist only of 7-bit ASCII lower-case characters and no spaces or dots, and be formatted as a valid DNS domain name. Otherwise, the hostname is not sent even if this option is true.

Added in version 255.

## `Hostname=`

Use this value for the hostname which is sent to the DHCPv6 server, instead of machine's hostname. Note that the specified hostname must consist only of 7-bit ASCII lower-case characters and no spaces or dots, and be formatted as a valid DNS domain name.

Added in version 255.

## `UseAddress=`

When true (the default), the IP addresses provided by the DHCPv6 server will be assigned.

Added in version 248.

## `UseCaptivePortal=`

When true (the default), the captive portal advertised by the DHCPv6 server will be recorded and made available to client programs and displayed in the [networkctl(1)](../networkctl.1.md) status output per-link.

Added in version 254.

## `UseDelegatedPrefix=`

When true (the default), the client will request the DHCPv6 server to delegate prefixes. If the server provides prefixes to be delegated, then subnets of the prefixes are assigned to the interfaces that have `DHCPPrefixDelegation=yes`. See also the `DHCPPrefixDelegation=` setting in the [Network] section, settings in the [DHCPPrefixDelegation] section, and [RFC 8415](https://www.rfc-editor.org/rfc/rfc8415.html#section-6.3).

Added in version 250.

## `UseDNS=`, `UseDNR=`, `UseNTP=`, `UseSIP=`, `UseHostname=`, `UseDomains=`, `NetLabel=`, `SendRelease=`

As in the [DHCPv4] section.

Added in version 243.

## `NFTSet=`

This applies the NFT set for the network configuration received with DHCP, like `NFTSet=` in [Address] section applies it to static configuration. See `NFTSet=` in [Address] section for more details. For `address` or `prefix` source types, the type of the element used in the NFT filter must be `ipv6_addr`.

Added in version 255.

## `WithoutRA=`

Allows DHCPv6 client to start without router advertisements's `managed` or `other configuration` flag. Takes one of `no`, `solicit`, or `information-request`. If this is not specified, `solicit` is used when `DHCPPrefixDelegation=` is enabled and `UplinkInterface=:self` is specified in the [DHCPPrefixDelegation] section. Otherwise, defaults to `no`, and the DHCPv6 client will be started when an RA is received. See also the `DHCPv6Client=` setting in the [IPv6AcceptRA] section.

Added in version 246.
