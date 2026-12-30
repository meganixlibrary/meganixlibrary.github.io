---
title: "systemd.network(5): [DHCPv4] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.network.html#%5BDHCPv4%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Network configuration"
part_of: "systemd.network.5.md"
---

# systemd.network(5): [DHCPv4] Section Options

The [DHCPv4] section configures the DHCPv4 client, if it is enabled with the `DHCP=` setting described above:

## `RequestAddress=`

Takes an IPv4 address. When specified, the Requested IP Address option (option code 50) is added with it to the initial DHCPDISCOVER message sent by the DHCP client. Defaults to unset, and an already assigned dynamic address to the interface is automatically picked.

Added in version 255.

## `SendHostname=`

When true (the default), the machine's hostname (or the value specified with `Hostname=`, described below) will be sent to the DHCP server. Note that the hostname must consist only of 7-bit ASCII lower-case characters and no spaces, and be formatted as a valid DNS domain name. A single-label hostname is sent as DHCP option 12 (Host Name, [RFC 2132](https://tools.ietf.org/html/rfc2132)); a multi-label hostname (FQDN) is sent instead as DHCP option 81 (Client FQDN, [RFC 4702](https://tools.ietf.org/html/rfc4702)). Otherwise, the hostname is not sent even if this option is true.

Added in version 215.

## `Hostname=`

Use this value for the hostname which is sent to the DHCP server, instead of machine's hostname. Note that the specified hostname must consist only of 7-bit ASCII lower-case characters and no spaces, and be formatted as a valid DNS domain name. Multi-label hostnames (FQDNs) are acceptable; see `SendHostname=` above for details.

Added in version 223.

## `MUDURL=`

When configured, the specified Manufacturer Usage Description (MUD) URL will be sent to the DHCPv4 server. Takes a URL of length up to 255 characters. A superficial verification that the string is a valid URL will be performed. DHCPv4 clients are intended to have at most one MUD URL associated with them. See [RFC 8520](https://tools.ietf.org/html/rfc8520).

MUD is an embedded software standard defined by the IETF that allows IoT device makers to advertise device specifications, including the intended communication patterns for their device when it connects to the network. The network can then use this to author a context-specific access policy, so the device functions only within those parameters.

Added in version 246.

## `ClientIdentifier=`

The DHCPv4 client identifier to use. Takes one of `mac` or `duid`. If set to `mac`, the MAC address of the link is used. If set to `duid`, an RFC4361-compliant Client ID, which is the combination of IAID and DUID, is used. IAID can be configured by `IAID=`. DUID can be configured by `DUIDType=` and `DUIDRawData=`. When `Anonymize=` is enabled, `mac` is unconditionally used and the specified value will be ignored. When unspecified, the value specified in the same setting in [networkd.conf(5)](../networkd.conf.5.md) will be used.

Added in version 220.

## `VendorClassIdentifier=`

The vendor class identifier used to identify vendor type and configuration.

Added in version 216.

## `UserClass=`

A DHCPv4 client can use UserClass option to identify the type or category of user or applications it represents. The information contained in this option is a string that represents the user class of which the client is a member. Each class sets an identifying string of information to be used by the DHCP service to classify clients. Takes a whitespace-separated list of strings.

Added in version 239.

## `DUIDType=`

Override the global `DUIDType=` setting for this network. See [networkd.conf(5)](../networkd.conf.5.md) for a description of possible values.

Added in version 230.

## `DUIDRawData=`

Override the global `DUIDRawData=` setting for this network. See [networkd.conf(5)](../networkd.conf.5.md) for a description of possible values.

Added in version 230.

## `IAID=`

The DHCP Identity Association Identifier (IAID) for the interface, a 32-bit unsigned integer.

Added in version 230.

## `RapidCommit=`

Takes a boolean. The DHCPv4 client can obtain configuration parameters from a DHCPv4 server through a rapid two-message exchange (discover and ack). When the rapid commit option is set by both the DHCPv4 client and the DHCPv4 server, the two-message exchange is used. Otherwise, the four-message exchange (discover, offer, request, and ack) is used. The two-message exchange provides faster client configuration. See [RFC 4039](https://tools.ietf.org/html/rfc4039) for details. Defaults to true when `Anonymize=no` and neither `AllowList=` nor `DenyList=` is specified, and false otherwise.

Added in version 255.

## `Anonymize=`

Takes a boolean. When true, the options sent to the DHCP server will follow the [RFC 7844](https://tools.ietf.org/html/rfc7844) (Anonymity Profiles for DHCP Clients) to minimize disclosure of identifying information. Defaults to false.

This option should only be set to true when `MACAddressPolicy=` is set to `random` (see [systemd.link(5)](../systemd.link.5.md)).

When true, `ClientIdentifier=mac`, `RapidCommit=no`, `SendHostname=no`, `Use6RD=no`, `UseCaptivePortal=no`, `UseMTU=no`, `UseNTP=no`, `UseSIP=no`, and `UseTimezone=no` are implied and these settings in the .network file are silently ignored. Also, `Hostname=`, `MUDURL=`, `RequestAddress=`, `RequestOptions=`, `SendOption=`, `SendVendorOption=`, `UserClass=`, and `VendorClassIdentifier=` are silently ignored.

With this option enabled DHCP requests will mimic those generated by Microsoft Windows, in order to reduce the ability to fingerprint and recognize installations. This means DHCP request sizes will grow and lease data will be more comprehensive than normally, though most of the requested data is not actually used.

Added in version 235.

## `RequestOptions=`

Sets request options to be sent to the server in the DHCPv4 request options list. A whitespace-separated list of integers in the range 1…254. Defaults to unset.

Added in version 244.

## `SendOption=`

Send an arbitrary raw option in the DHCPv4 request. Takes a DHCP option number, data type and data separated with a colon (`option:type:value`). The option number must be an integer in the range 1…254. The type takes one of `uint8`, `uint16`, `uint32`, `ipv4address`, or `string`. Special characters in the data string may be escaped using [C-style escapes](https://en.wikipedia.org/wiki/Escape_sequences_in_C#Table_of_escape_sequences). This setting can be specified multiple times. If an empty string is specified, then all options specified earlier are cleared. Defaults to unset.

Added in version 244.

## `SendVendorOption=`

Send an arbitrary vendor option in the DHCPv4 request. Takes a DHCP option number, data type and data separated with a colon (`option:type:value`). The option number must be an integer in the range 1…254. The type takes one of `uint8`, `uint16`, `uint32`, `ipv4address`, or `string`. Special characters in the data string may be escaped using [C-style escapes](https://en.wikipedia.org/wiki/Escape_sequences_in_C#Table_of_escape_sequences). This setting can be specified multiple times. If an empty string is specified, then all options specified earlier are cleared. Defaults to unset.

Added in version 246.

## `IPServiceType=`

Takes one of the special values `none`, `CS6`, or `CS4`. When `none` no IP service type is set to the packet sent from the DHCPv4 client. When `CS6` (network control) or `CS4` (realtime), the corresponding service type will be set. Defaults to `CS6`.

Added in version 244.

## `SocketPriority=`

The Linux socket option `SO_PRIORITY` applied to the raw IP socket used for initial DHCPv4 messages. Unset by default. Usual values range from 0 to 6. More details about `SO_PRIORITY` socket option in [socket(7)](https://man7.org/linux/man-pages/man7/socket.7.html). Can be used in conjunction with [VLAN] section `EgressQOSMaps=` setting of .netdev file to set the 802.1Q VLAN ethernet tagged header priority, see [systemd.netdev(5)](../systemd.netdev.5.md).

Added in version 253.

## `BOOTP=`

Takes a boolean. When enabled, the DHCPv4 client will be configured to communicate with BOOTP servers, rather than with DHCP servers. Defaults to off.

Added in version 258.

## `Label=`

Specifies the label for the IPv4 address received from the DHCP server. The label must be a 7-bit ASCII string with a length of 1…15 characters. Defaults to unset.

Added in version 250.

## `UseDNS=`

When true (the default), the DNS servers received from the DHCP server will be used.

This corresponds to the `nameserver` option in [resolv.conf(5)](https://man7.org/linux/man-pages/man5/resolv.conf.5.html).

Added in version 211.

## `RoutesToDNS=`

When true, the routes to the DNS servers received from the DHCP server will be configured. When `UseDNS=` is disabled, this setting is ignored. Defaults to true.

Added in version 243.

## `UseNTP=`

When true (the default), the NTP servers received from the DHCP server will be used by `systemd-timesyncd.service`.

Added in version 220.

## `RoutesToNTP=`

When true, the routes to the NTP servers received from the DHCP server will be configured. When `UseNTP=` is disabled, this setting is ignored. Defaults to true.

Added in version 249.

## `UseSIP=`

When true (the default), the SIP servers received from the DHCP server will be collected and made available to client programs.

Added in version 244.

## `UseCaptivePortal=`

When true (the default), the captive portal advertised by the DHCP server will be recorded and made available to client programs and displayed in the [networkctl(1)](../networkctl.1.md) status output per-link.

Added in version 254.

## `UseDNR=`

When true, designated resolvers advertised by the DHCP server will be used as encrypted DNS servers. See [RFC 9463](https://datatracker.ietf.org/doc/html/rfc9463).

Defaults to unset, and the value for `UseDNS=` will be used.

Added in version 257.

## `UseMTU=`

When true, the interface maximum transmission unit from the DHCP server will be used on the current link. If `MTUBytes=` is set, then this setting is ignored. Defaults to false.

Note, some drivers will reset the interfaces if the MTU is changed. For such interfaces, please try to use `IgnoreCarrierLoss=` with a short timespan, e.g. `3 seconds`.

Added in version 211.

## `UseHostname=`

When true (the default), the hostname received from the DHCP server will be set as the transient hostname of the system.

Added in version 211.

## `UseDomains=`

Takes a boolean, or the special value `route`. When true, the domain name received from the DHCP server will be used as DNS search domain over this link, similarly to the effect of the `Domains=` setting. If set to `route`, the domain name received from the DHCP server will be used for routing DNS queries only, but not for searching, similarly to the effect of the `Domains=` setting when the argument is prefixed with `~`.

When unspecified, the value specified in the same setting in the [Network] section will be used. When it is unspecified, the value specified in the same setting in the [DHCPv4] section in [networkd.conf(5)](../networkd.conf.5.md) will be used. When it is unspecified, the value specified in the same setting in the [Network] section in [networkd.conf(5)](../networkd.conf.5.md) will be used. When none of them are specified, defaults to `no`.

It is recommended to enable this option only on trusted networks, as setting this affects resolution of all hostnames, in particular of single-label names. It is generally safer to use the supplied domain only as routing domain, rather than as search domain, in order to not have it affect local resolution of single-label names.

When set to true, this setting corresponds to the `domain` option in [resolv.conf(5)](https://man7.org/linux/man-pages/man5/resolv.conf.5.html).

Added in version 216.

## `UseRoutes=`

When true (the default), the static routes will be requested from the DHCP server and added to the routing table with a metric of 1024, and a scope of `global`, `link` or `host`, depending on the route's destination and gateway. If the destination is on the local host, e.g., 127.x.x.x, or the same as the link's own address, the scope will be set to `host`. Otherwise, if the gateway is null (a direct route), a `link` scope will be used. For anything else, scope defaults to `global`.

Added in version 215.

## `RouteMetric=`

Set the routing metric for routes specified by the DHCP server (including the prefix route added for the specified prefix). Takes an unsigned integer in the range 0…4294967295. Defaults to 1024.

Added in version 217.

## `RouteTable=num`

The table identifier for DHCP routes. Takes one of predefined names `default`, `main`, and `local`, and names defined in `RouteTable=` in [networkd.conf(5)](../networkd.conf.5.md), or a number between 1…4294967295.

When used in combination with `VRF=`, the VRF's routing table is used when this parameter is not specified.

Added in version 232.

## `RouteMTUBytes=`

Specifies the MTU for the DHCP routes. Please see the [Route] section for further details.

Added in version 245.

## `QuickAck=`

Takes a boolean. When true, the TCP quick ACK mode is enabled for the routes configured by the acquired DHCPv4 lease. When unset, the kernel's default will be used.

Added in version 253.

## `InitialCongestionWindow=`

As in the [Route] section.

Added in version 255.

## `InitialAdvertisedReceiveWindow=`

As in the [Route] section.

Added in version 255.

## `UseGateway=`

When true, and the DHCP server provides a Router option, the default gateway based on the router address will be configured. Defaults to unset, and the value specified with `UseRoutes=` will be used.

Note, when the server provides both the Router and Classless Static Routes option, and `UseRoutes=` is enabled, the Router option is always ignored regardless of this setting. See [RFC 3442](https://datatracker.ietf.org/doc/html/rfc3442).

Added in version 246.

## `UseTimezone=`

When true, the timezone received from the DHCP server will be set as timezone of the local system. Defaults to false.

Added in version 226.

## `Use6RD=`

When true, subnets of the received IPv6 prefix are assigned to downstream interfaces which enables `DHCPPrefixDelegation=`. See also `DHCPPrefixDelegation=` in the [Network] section, the [DHCPPrefixDelegation] section, and [RFC 5969](https://tools.ietf.org/html/rfc5969). Defaults to false.

Added in version 250.

## `UnassignedSubnetPolicy=`

Takes `none`, or one of the reject types: `unreachable`, `prohibit`, `blackhole`, or `throw`. If a reject type is specified, the reject route corresponding to the acquired 6RD prefix will be configured. For example, when `unreachable`,

```
unreachable 2001:db8::/56 dev lo proto dhcp metric 1024 pref medium
```

will be configured. See [RFC 7084](https://datatracker.ietf.org/doc/html/rfc7084). If `none` is specified, such route will not be configured. This may be useful when custom firewall rules that handle packets for unassigned subnets will be configured. Defaults to `unreachable`.

Added in version 257.

## `IPv6OnlyMode=`

When true, the DHCPv4 configuration will be delayed by the timespan provided by the DHCP server and skip to configure dynamic IPv4 network connectivity if IPv6 connectivity is provided within the timespan. See [RFC 8925](https://tools.ietf.org/html/rfc8925). Defaults to false.

Added in version 255.

## `FallbackLeaseLifetimeSec=`

Allows one to set DHCPv4 lease lifetime when DHCPv4 server does not send the lease lifetime. Takes one of `forever` or `infinity`. If specified, the acquired address never expires. Defaults to unset.

Added in version 246.

## `RequestBroadcast=`

Request the server to use broadcast messages before the IP address has been configured. This is necessary for devices that cannot receive RAW packets, or that cannot receive packets at all before an IP address has been configured. On the other hand, this must not be enabled on networks where broadcasts are filtered out.

Added in version 216.

## `MaxAttempts=`

Specifies how many times the DHCPv4 client configuration should be attempted. Takes a number or `infinity`. Defaults to `infinity`. Note that the time between retries is increased exponentially, up to approximately one per minute, so the network will not be overloaded even if this number is high. The default is suitable in most circumstances.

Added in version 243.

## `ListenPort=`

Set the port from which the DHCP client packets originate.

Added in version 233.

## `ServerPort=`

Set the port on which the DHCP server is listening.

Added in version 256.

## `DenyList=`

A whitespace-separated list of IPv4 addresses. Each address can optionally take a prefix length after `/`. DHCP offers from servers in the list are rejected. Note that if `AllowList=` is configured then `DenyList=` is ignored.

Note that this filters only DHCP offers, so the filtering might not work when `RapidCommit=` is enabled. See also `RapidCommit=` above.

Added in version 246.

## `AllowList=`

A whitespace-separated list of IPv4 addresses. Each address can optionally take a prefix length after `/`. DHCP offers from servers in the list are accepted.

Note that this filters only DHCP offers, so the filtering might not work when `RapidCommit=` is enabled. See also `RapidCommit=` above.

Added in version 246.

## `SendRelease=`

When true, the DHCPv4 client sends a DHCP release packet when it stops. Defaults to true.

Added in version 243.

## `SendDecline=`

A boolean. When true, `systemd-networkd` performs IPv4 Duplicate Address Detection to the acquired address by the DHCPv4 client. If duplicate is detected, the DHCPv4 client rejects the address by sending a `DHCPDECLINE` packet to the DHCP server, and tries to obtain an IP address again. See [RFC 5227](https://tools.ietf.org/html/rfc5227). Defaults to false.

Added in version 245.

## `NetLabel=`

This applies the NetLabel for the addresses received with DHCP, like `NetLabel=` in [Address] section applies it to statically configured addresses. See `NetLabel=` in [Address] section for more details.

Added in version 252.

## `NFTSet=`

This applies the NFT set for the network configuration received with DHCP, like `NFTSet=` in [Address] section applies it to static configuration. See `NFTSet=` in [Address] section for more details. For `address` or `prefix` source types, the type of the element used in the NFT filter must be `ipv4_addr`.

Added in version 255.
