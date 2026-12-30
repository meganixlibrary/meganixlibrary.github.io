---
title: "systemd.network(5): [Network] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.network.html#%5BNetwork%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Network configuration"
part_of: "systemd.network.5.md"
---

# systemd.network(5): [Network] Section Options

The [Network] section accepts the following keys:

## `Description=`

A description of the device. This is only used for presentation purposes.

Added in version 211.

## `DHCP=`

Enables DHCPv4 and/or DHCPv6 client support. Accepts `yes`, `no`, `ipv4`, or `ipv6`. Defaults to `no`.

Note that DHCPv6 will by default be triggered by Router Advertisements, if reception is enabled, regardless of this parameter. By explicitly enabling DHCPv6 support here, the DHCPv6 client will be started in the mode specified by the `WithoutRA=` setting in the [DHCPv6] section, regardless of the presence of routers on the link, or what flags the routers pass. See `IPv6AcceptRA=`.

Furthermore, note that by default the domain name specified through DHCP is not used for name resolution. See option `UseDomains=` below.

See the [DHCPv4] or [DHCPv6] sections below for further configuration options for the DHCP client support.

Added in version 211.

## `DHCPRelay=`

Takes one of `upstream` or `downstream`. When specified, the host acts as a DHCP relay agent. When set to `upstream`, the interface behaves as an upstream interface of the DHCP relay agent. When set to `downstream`, the interface behaves as a downstream interface of the DHCP relay agent. To make the DHCP relay agent work, at least one upstream interface and one downstream interface must be configured on the host. This requires `ServerAddress=` in the [DHCPRelay] section to be configured in `networkd.conf`. If `ServerAddress=` is not configured, this setting is ignored. See [networkd.conf(5)](../networkd.conf.5.md) for more details about `ServerAddress=` and other host-wide settings. Also, further per-interface settings can be configured in the [DHCPRelay] section described below. Defaults to unset, and the interface is not used for DHCP relay forwarding.

Added in version 261.

## `DHCPServer=`

Takes a boolean. If set to `yes`, DHCPv4 server will be started. Defaults to `no`. Further settings for the DHCP server may be set in the [DHCPServer] section described below.

Even if this is enabled, the DHCP server will not be started automatically and wait for the persistent storage being ready to load/save leases in the storage, unless `PersistLeases=no/runtime` is specified in the [DHCPServer] section. It will be started after `systemd-networkd-persistent-storage.service` is started, which calls `networkctl persistent-storage yes`. See [networkctl(1)](../networkctl.1.md) for more details.

Added in version 215.

## `LinkLocalAddressing=`

Enables link-local address autoconfiguration. Accepts a boolean, `ipv4`, and `ipv6`. An IPv6 link-local address is configured when `yes` or `ipv6`. An IPv4 link-local address is configured when `yes` or `ipv4` and when DHCPv4 autoconfiguration has been unsuccessful for some time. (IPv4 link-local address autoconfiguration will usually happen in parallel with repeated attempts to acquire a DHCPv4 lease).

Defaults to `no` when `KeepMaster=` or `Bridge=` is set or when the specified `MACVLAN=`/`MACVTAP=` has `Mode=passthru`, or `ipv6` otherwise.

When IPv4 link-local addressing is enabled, `ARP=` is enabled unless if it is explicitly configured.

Added in version 219.

## `IPv6LinkLocalAddressGenerationMode=`

Specifies how IPv6 link-local address is generated. Takes one of `eui64`, `none`, `stable-privacy` and `random`. When unset, `stable-privacy` is used if `IPv6StableSecretAddress=` is specified, and if not, `eui64` is used. Note that if `LinkLocalAddressing=` is `no` or `ipv4`, then `IPv6LinkLocalAddressGenerationMode=` will be ignored. Also, even if `LinkLocalAddressing=` is `yes` or `ipv6`, setting `IPv6LinkLocalAddressGenerationMode=none` disables to configure an IPv6 link-local address.

Added in version 246.

## `IPv6StableSecretAddress=`

Takes an IPv6 address. The specified address will be used as a stable secret for generating IPv6 link-local address. If this setting is specified, and `IPv6LinkLocalAddressGenerationMode=` is unset, then `IPv6LinkLocalAddressGenerationMode=stable-privacy` is implied. If this setting is not specified, and `stable-privacy` is set to `IPv6LinkLocalAddressGenerationMode=`, then a stable secret address will be generated from the local machine ID and the interface name.

Added in version 249.

## `IPv4LLStartAddress=`

Specifies the first IPv4 link-local address to try. Takes an IPv4 address for example 169.254.1.2, from the link-local address range: 169.254.0.0/16 except for 169.254.0.0/24 and 169.254.255.0/24. This setting may be useful if the device should always have the same address as long as there is no address conflict. When unset, a random address will be automatically selected. Defaults to unset.

Added in version 252.

## `IPv4LLRoute=`

Takes a boolean. If set to true, sets up the route needed for non-IPv4LL hosts to communicate with IPv4LL-only hosts. Defaults to false.

Added in version 216.

## `DefaultRouteOnDevice=`

Takes a boolean. If set to true, sets up the IPv4 default route bound to the interface. Defaults to false. This is useful when creating routes on point-to-point interfaces. This is equivalent to e.g. the following,

```
ip route add default dev veth99
```

or,

```
[Route]
Gateway=0.0.0.0
```

Currently, there are no way to specify e.g., the table for the route configured by this setting. To configure the default route with such an additional property, please use the following instead:

```
[Route]
Gateway=0.0.0.0
Table=1234
```

If you'd like to create an IPv6 default route bound to the interface, please use the following:

```
[Route]
Gateway=::
Table=1234
```

Added in version 243.

## `LLMNR=`

Takes a boolean or `resolve`. When true, enables [Link-Local Multicast Name Resolution](https://tools.ietf.org/html/rfc4795) on the link. When set to `resolve`, only resolution is enabled, but not host registration and announcement. Defaults to true. This setting is read by [systemd-resolved.service(8)](../systemd-resolved.service.8.md).

Added in version 216.

## `MulticastDNS=`

Takes a boolean or `resolve`. When true, enables [Multicast DNS](https://tools.ietf.org/html/rfc6762) support on the link. When set to `resolve`, only resolution is enabled, but not host or service registration and announcement. Defaults to false. This setting is read by [systemd-resolved.service(8)](../systemd-resolved.service.8.md).

Added in version 229.

## `DNSOverTLS=`

Takes a boolean or `opportunistic`. When true, enables [DNS-over-TLS](https://tools.ietf.org/html/rfc7858) support on the link. When set to `opportunistic`, compatibility with non-DNS-over-TLS servers is increased, by automatically turning off DNS-over-TLS servers in this case. This option defines a per-interface setting for [resolved.conf(5)](../resolved.conf.5.md)'s global `DNSOverTLS=` option. Defaults to unset, and the global setting will be used. This setting is read by [systemd-resolved.service(8)](../systemd-resolved.service.8.md).

Added in version 239.

## `DNSSEC=`

Takes a boolean or `allow-downgrade`. When true, enables [DNSSEC](https://tools.ietf.org/html/rfc4033) DNS validation support on the link. When set to `allow-downgrade`, compatibility with non-DNSSEC capable networks is increased, by automatically turning off DNSSEC in this case. This option defines a per-interface setting for [resolved.conf(5)](../resolved.conf.5.md)'s global `DNSSEC=` option. Defaults to unset, and the global setting will be used. This setting is read by [systemd-resolved.service(8)](../systemd-resolved.service.8.md).

Added in version 229.

## `DNSSECNegativeTrustAnchors=`

A space-separated list of DNSSEC negative trust anchor domains. If specified and DNSSEC is enabled, look-ups done via the interface's DNS server will be subject to the list of negative trust anchors, and not require authentication for the specified domains, or anything below it. Use this to disable DNSSEC authentication for specific private domains, that cannot be proven valid using the Internet DNS hierarchy. Defaults to the empty list. This setting is read by [systemd-resolved.service(8)](../systemd-resolved.service.8.md).

Added in version 229.

## `LLDP=`

Controls support for Ethernet LLDP packet reception. LLDP is a link-layer protocol commonly implemented on professional routers and bridges which announces which physical port a system is connected to, as well as other related data. Accepts a boolean or the special value `routers-only`. When true, incoming LLDP packets are accepted and a database of all LLDP neighbors maintained. If `routers-only` is set only LLDP data of various types of routers is collected and LLDP data about other types of devices ignored (such as stations, telephones and others). If false, LLDP reception is disabled. Defaults to `routers-only`. Use [networkctl(1)](../networkctl.1.md) to query the collected neighbor data. LLDP is only available on Ethernet links. See `EmitLLDP=` below for enabling LLDP packet emission from the local system.

Added in version 219.

## `EmitLLDP=`

Controls support for Ethernet LLDP packet emission. Accepts a boolean parameter or the special values `nearest-bridge`, `non-tpmr-bridge` and `customer-bridge`. Defaults to false, which turns off LLDP packet emission. If not false, a short LLDP packet with information about the local system is sent out in regular intervals on the link. The LLDP packet will contain information about the local hostname, the local machine ID (as stored in [machine-id(5)](../machine-id.5.md)) and the local interface name, as well as the pretty hostname of the system (as set in [machine-info(5)](../machine-info.5.md)). LLDP emission is only available on Ethernet links. Note that this setting passes data suitable for identification of host to the network and should thus not be enabled on untrusted networks, where such identification data should not be made available. Use this option to permit other systems to identify on which interfaces they are connected to this system. The three special values control propagation of the LLDP packets. The `nearest-bridge` setting permits propagation only to the nearest connected bridge, `non-tpmr-bridge` permits propagation across Two-Port MAC Relays, but not any other bridges, and `customer-bridge` permits propagation until a customer bridge is reached. For details about these concepts, see [IEEE 802.1AB-2016](https://standards.ieee.org/findstds/standard/802.1AB-2016.html). Note that configuring this setting to true is equivalent to `nearest-bridge`, the recommended and most restricted level of propagation. See `LLDP=` above for an option to enable LLDP reception.

Added in version 230.

## `BindCarrier=`

A link name or a list of link names. When set, controls the behavior of the current link. When all links in the list are in an operational down state, the current link is brought down. When at least one link has carrier, the current interface is brought up.

This forces `ActivationPolicy=` to be set to `bound`.

Added in version 220.

## `Address=`

A static IPv4 or IPv6 address and its prefix length, separated by a `/` character. Specify this key more than once to configure several addresses. The format of the address must be as described in [inet_pton(3)](https://man7.org/linux/man-pages/man3/inet_pton.3.html). This is a short-hand for an [Address] section only containing an Address key (see below). This option may be specified more than once.

If the specified address is `0.0.0.0` (for IPv4) or `::` (for IPv6), a new address range of the requested size is automatically allocated from a system-wide pool of unused ranges. Note that the prefix length must be equal or larger than 8 for IPv4, and 64 for IPv6. The allocated range is checked against all current network interfaces and all known network configuration files to avoid address range conflicts. The default system-wide pool consists of 192.168.0.0/16, 172.16.0.0/12 and 10.0.0.0/8 for IPv4, and fd00::/8 for IPv6. This functionality is useful to manage a large number of dynamically created network interfaces with the same network configuration and automatic address range assignment.

If an IPv4 link-local address (169.254.0.0/16) is specified, IPv4 Address Conflict Detection ([RFC 5227](https://tools.ietf.org/html/rfc5227)) is enabled for the address. To assign an IPv4 link-local address without IPv4 Address Conflict Detection, please use [Address] section to configure the address and disable `DuplicateAddressDetection=`.

```
[Address]
Address=169.254.10.1/24
DuplicateAddressDetection=none
```

If an empty string is specified, then the all previous assignments in both [Network] and [Address] sections are cleared.

Added in version 211.

## `Gateway=`

The gateway address, which must be in the format described in [inet_pton(3)](https://man7.org/linux/man-pages/man3/inet_pton.3.html). This is a short-hand for a [Route] section only containing a `Gateway=` key. This option may be specified more than once.

If an empty string is specified, then the all previous assignments in both [Network] and [Route] sections are cleared.

Added in version 211.

## `DNS=`

A DNS server address, which must be in the format described in [inet_pton(3)](https://man7.org/linux/man-pages/man3/inet_pton.3.html). This option may be specified more than once. Each address can optionally take a port number separated with `:`, a network interface name or index separated with `%`, and a Server Name Indication (SNI) separated with `#`. When IPv6 address is specified with a port number, then the address must be in the square brackets. That is, the acceptable full formats are `111.222.333.444:9953%ifname#example.com` for IPv4 and `[1111:2222::3333]:9953%ifname#example.com` for IPv6. If an empty string is assigned, then the all previous assignments are cleared. This setting is read by [systemd-resolved.service(8)](../systemd-resolved.service.8.md).

Added in version 211.

## `UseDomains=`

Specifies the protocol-independent default value for the same settings in [IPv6AcceptRA], [DHCPv4], and [DHCPv6] sections below. Takes a boolean, or the special value `route`. See also the same setting in [DHCPv4] below. Defaults to unset.

Added in version 256.

## `Domains=`

A whitespace-separated list of domains which should be resolved using the DNS servers on this link. Each item in the list should be a domain name, optionally prefixed with a tilde (`~`). The domains with the prefix are called "routing-only domains". The domains without the prefix are called "search domains" and are first used as search suffixes for extending single-label hostnames (hostnames containing no dots) to become fully qualified domain names (FQDNs). If a single-label hostname is resolved on this interface, each of the specified search domains are appended to it in turn, converting it into a fully qualified domain name, until one of them may be successfully resolved.

Both "search" and "routing-only" domains are used for routing of DNS queries: look-ups for hostnames ending in those domains (hence also single label names, if any "search domains" are listed), are routed to the DNS servers configured for this interface. The domain routing logic is particularly useful on multi-homed hosts with DNS servers serving particular private DNS zones on each interface.

The "routing-only" domain `~.` (the tilde indicating definition of a routing domain, the dot referring to the DNS root domain which is the implied suffix of all valid DNS names) has special effect. It causes all DNS traffic which does not match another configured domain routing entry to be routed to DNS servers specified for this interface. This setting is useful to prefer a certain set of DNS servers if a link on which they are connected is available.

This setting is read by [systemd-resolved.service(8)](../systemd-resolved.service.8.md). "Search domains" correspond to the `domain` and `search` entries in [resolv.conf(5)](https://man7.org/linux/man-pages/man5/resolv.conf.5.html). Domain name routing has no equivalent in the traditional glibc API, which has no concept of domain name servers limited to a specific link.

This option may be specified more than once. If an empty string is assigned, then the all previous assignments are cleared.

Added in version 216.

## `DNSDefaultRoute=`

Takes a boolean argument. If true, this link's configured DNS servers are used for resolving domain names that do not match any link's configured `Domains=` setting. If false, this link's configured DNS servers are never used for such domains, and are exclusively used for resolving names that match at least one of the domains configured on this link. If not specified, defaults to an automatic mode: queries not matching any link's configured domains will be routed to this link if it has no routing-only domains configured.

Added in version 240.

## `NTP=`

An NTP server address (either an IP address, or a hostname). This option may be specified more than once. This setting is read by [systemd-timesyncd.service(8)](../systemd-timesyncd.service.8.md).

Added in version 216.

## `IPv4Forwarding=`

Configures IPv4 packet forwarding for the interface. Takes a boolean value. This controls the `net.ipv4.conf.INTERFACE.forwarding` sysctl option of the network interface. See [IP Sysctl](https://docs.kernel.org/networking/ip-sysctl.html) for more details about the sysctl option. Defaults to true if `IPMasquerade=` is enabled for IPv4, otherwise the value specified to the same setting in [networkd.conf(5)](../networkd.conf.5.md) will be used. If none of them are specified, the sysctl option will not be changed.

To control the global setting, use the same setting in [networkd.conf(5)](../networkd.conf.5.md).

Added in version 256.

## `IPv6Forwarding=`

Configures interface-specific host/router behaviour. Takes a boolean value. This controls the `net.ipv6.conf.INTERFACE.forwarding` sysctl option of the network interface. See [IP Sysctl](https://docs.kernel.org/networking/ip-sysctl.html) for more details about the sysctl option. Defaults to true if `IPMasquerade=` is enabled for IPv6 or `IPv6SendRA=` is enabled, otherwise the value specified to the same setting in [networkd.conf(5)](../networkd.conf.5.md) will be used. If none of them are specified, the sysctl option will not be changed.

To control the global setting, use the same setting in [networkd.conf(5)](../networkd.conf.5.md).

Note, unlike `IPv4Forwarding=`, enabling per-interface `IPv6Forwarding=` on two or more interfaces *DOES NOT* make IPv6 packets forwarded within the interfaces. This setting just controls the per-interface sysctl value, and the sysctl value is not directly correlated to whether packets are forwarded. To ensure IPv6 packets forwarded, the global setting in [networkd.conf(5)](../networkd.conf.5.md) needs to be enabled.

Added in version 256.

## `IPMasquerade=`

Configures IP masquerading for the network interface. If enabled, packets forwarded from the network interface will appear as coming from the local host. Typically, this should be enabled on the downstream interface of routers. Takes one of `ipv4`, `ipv6`, `both`, or `no`. Defaults to `no`. Note that any positive boolean values such as `yes` or `true` are now deprecated. Please use one of the values above. Specifying `ipv4` or `both` implies `IPv4Forwarding=` settings in both .network file for this interface and the global [networkd.conf(5)](../networkd.conf.5.md) unless they are explicitly specified. Similarly for `IPv6Forwarding=` when `ipv6` or `both` is specified. See `IPv4Forwarding=`/`IPv6Forwarding=` in the above for the per-link settings, and [networkd.conf(5)](../networkd.conf.5.md) for the global settings.

Added in version 219.

## `IPv6PrivacyExtensions=`

Configures use of stateless temporary addresses that change over time (see [RFC 4941](https://tools.ietf.org/html/rfc4941), Privacy Extensions for Stateless Address Autoconfiguration in IPv6). Takes a boolean or the special values `prefer-public` and `kernel`. When true, enables the privacy extensions and prefers temporary addresses over public addresses. When `prefer-public`, enables the privacy extensions, but prefers public addresses over temporary addresses. When false, the privacy extensions remain disabled. When `kernel`, the kernel's default setting will be left in place. When unspecified, the value specified in the same setting in [networkd.conf(5)](../networkd.conf.5.md), which defaults to `no`, will be used.

Added in version 222.

## `IPv6AcceptRA=`

Takes a boolean. Controls IPv6 Router Advertisement (RA) reception support for the interface. If true, RAs are accepted; if false, RAs are ignored. When RAs are accepted, they may trigger the start of the DHCPv6 client if the relevant flags are set in the RA data, or if no routers are found on the link.

This cannot be enabled on devices aggregated in a bond device, or when IPv6 link-local addressing (see `LinkLocalAddressing=`) or multicasting (see `Multicast=`) is disabled. Note, multicasting is disabled by default for some configurations, e.g. bridge ports. Hence, in that case `Multicast=` needs to be explicitly enabled to make this feature usable. When `IPv6SendRA=`, `IPv6Forwarding=`, or `IPMasquerade=` is enabled, this feature is disabled by default, but can be overridden by explicitly enabling this setting. Note, `IPv6Forwarding=` may be indirectly enabled when the global setting with the same name is enabled, or when `IPMasquerade=` is enabled on *any other interfaces*. See also `IPv6Forwarding=` and `IPMasquerade=` for more details. Enabled by default otherwise.

Further settings for the IPv6 RA support may be configured in the [IPv6AcceptRA] section, see below.

Also see [IP Sysctl](https://docs.kernel.org/networking/ip-sysctl.html) in the kernel documentation regarding `accept_ra`, but note that systemd's setting of `1` (i.e. true) corresponds to kernel's setting of `2`.

Note that kernel's implementation of the IPv6 RA protocol is always disabled, regardless of this setting. If this option is enabled, a userspace implementation of the IPv6 RA protocol is used, and the kernel's own implementation remains disabled, since `systemd-networkd` needs to know all details supplied in the advertisements, and these are not available from the kernel if the kernel's own implementation is used.

Added in version 231.

## `IPv6DuplicateAddressDetection=`

Configures the amount of IPv6 Duplicate Address Detection (DAD) probes to send. When unset, the kernel's default will be used.

Added in version 228.

## `IPv6HopLimit=`

Configures IPv6 Hop Limit. Takes an integer in the range 1…255. For each router that forwards the packet, the hop limit is decremented by 1. When the hop limit field reaches zero, the packet is discarded. When unset, the kernel's default will be used.

Added in version 228.

## `IPv6RetransmissionTimeSec=`

Configures IPv6 Retransmission Time. The time between retransmitted Neighbor Solicitation messages. Used by address resolution and the Neighbor Unreachability Detection algorithm. A value of zero is ignored and the kernel's current value will be used. Defaults to unset, and the kernel's current value will be used.

Added in version 256.

## `IPv4DuplicateAddressDetectionTimeoutSec=`

Configures the maximum timeout for IPv4 Duplicate Address Detection (RFC 5227). Must be a value between 1 millisecond and 60 seconds. If set, Duplicate Address Detection takes a randomized time between 57% (4/7) and 100% of the given value. If unset, defaults to 200 milliseconds.

Added in version 258.

## `IPv4ReversePathFilter=`

Configure IPv4 Reverse Path Filtering. If enabled, when an IPv4 packet is received, the machine will first check whether the *source* of the packet would be routed through the interface it came in. If there is no route to the source on that interface, the machine will drop the packet. Takes one of `no`, `strict`, or `loose`. When `no`, no source validation will be done. When `strict`, each incoming packet is tested against the FIB and if the incoming interface is not the best reverse path, the packet check will fail. By default, failed packets are discarded. When `loose`, each incoming packet's source address is tested against the FIB. The packet is dropped only if the source address is not reachable via any interface on that router. See [RFC 3704](https://tools.ietf.org/html/rfc1027). When unset, the kernel's default will be used.

Added in version 255.

## `MulticastIGMPVersion=`

Configures IPv4 Multicast IGMP Version to be used, and controls the value of `/proc/sys/net/ipv4/conf/INTERFACE/force_igmp_version`. Takes one of `no`, `v1`, `v2`, or `v3`. When `no`, no enforcement of an IGMP version is applied. IGMPv1/v2 fallbacks are allowed, and `systemd-networkd` will return to IGMPv3 mode after all IGMPv1/v2 Querier Present timers have expired. When `v1`, use of IGMP version 1 is enforced. An IGMPv1 report will be returned even if IGMPv2/v3 queries are received. When `v2`, use of IGMP version 2 is enforced. An IGMPv2 report will be returned if an IGMPv2/v3 query is received. `systemd-networkd` will fall back to IGMPv1 if an IGMPv1 query is received. When `v3`, use of IGMP version 3 is enforced, and the response is the same as with `no`. Defaults to unset — the sysctl is not set.

Added in version 257.

## `IPv4AcceptLocal=`

Takes a boolean. Accept packets with local source addresses. In combination with suitable routing, this can be used to direct packets between two local interfaces over the wire and have them accepted properly. When unset, the kernel's default will be used.

Added in version 246.

## `IPv4RouteLocalnet=`

Takes a boolean. When true, the kernel does not consider loopback addresses as martian source or destination while routing. This enables the use of 127.0.0.0/8 for local routing purposes. When unset, the kernel's default will be used.

Added in version 248.

## `IPv4SrcValidMark=`

Takes a boolean. When enabled, the packet's firewall mark (fwmark) is included in the reverse path filter route lookup for source address validation on this interface. This is particularly useful for policy routing setups where packets may arrive with source addresses that are only valid in routing tables selected by their fwmark. When unset, the kernel's default will be used.

Added in version 261.

## `IPv4ProxyARP=`

Takes a boolean. Configures proxy ARP for IPv4. Proxy ARP is the technique in which one host, usually a router, answers ARP requests intended for another machine. By "faking" its identity, the router accepts responsibility for routing packets to the "real" destination. See [RFC 1027](https://tools.ietf.org/html/rfc1027). When unset, the kernel's default will be used.

Added in version 233.

## `IPv4ProxyARPPrivateVLAN=`

Takes a boolean. Configures proxy ARP private VLAN for IPv4, also known as VLAN aggregation, private VLAN, source-port filtering, port-isolation, or MAC-forced forwarding.

This variant of the ARP proxy technique will allow the ARP proxy to reply back to the same interface.

See [RFC 3069](https://tools.ietf.org/html/rfc3069). When unset, the kernel's default will be used.

Added in version 256.

## `IPv6ProxyNDP=`

Takes a boolean. Configures proxy NDP for IPv6. Proxy NDP (Neighbor Discovery Protocol) is a technique for IPv6 to allow routing of addresses to a different destination when peers expect them to be present on a certain physical link. In this case, a router answers Neighbour Advertisement messages intended for another machine by offering its own MAC address as destination. Unlike proxy ARP for IPv4, it is not enabled globally, but will only send Neighbour Advertisement messages for addresses in the IPv6 neighbor proxy table, which can also be shown by `ip -6 neighbour show proxy`. `systemd-networkd` will control the per-interface \`proxy_ndp\` switch for each configured interface depending on this option. When unset, the kernel's default will be used.

Added in version 234.

## `ProxyNeighbor=`

Takes an IPv4 or IPv6 address for which ARP requests or Neighbour Advertisement messages will be proxied. This option may be specified more than once. `systemd-networkd` will add the specified address to the kernel's neighbour proxy table. For an IPv4 address, a proxy ARP entry will be added. For an IPv6 address, a proxy NDP entry will be added. When an IPv6 address is specified, `IPv6ProxyNDP=yes` is implied. If `IPv6ProxyNDP=` is explicitly disabled, IPv6 addresses specified with `ProxyNeighbor=` are ignored. Note, unlike IPv6, specifying an IPv4 address does *not* imply `IPv4ProxyARP=`.

Added in version 262.

## `IPv6SendRA=`

Whether to enable or disable Router Advertisement sending on a link. Takes a boolean value. When enabled, prefixes configured in [IPv6Prefix] sections and routes configured in the [IPv6RoutePrefix] sections are distributed as defined in the [IPv6SendRA] section. If `DHCPPrefixDelegation=` is enabled, then the delegated prefixes are also distributed. See `DHCPPrefixDelegation=` setting and the [IPv6SendRA], [IPv6Prefix], [IPv6RoutePrefix], and [DHCPPrefixDelegation] sections for more configuration options.

If enabled, `IPv6Forwarding=` on this interface is also enabled, unless the setting is explicitly specified. See `IPv6Forwarding=` in the above for more details.

Added in version 247.

## `DHCPPrefixDelegation=`

Takes a boolean value. When enabled, requests subnet prefixes on another link via the DHCPv6 protocol or via the 6RD option in the DHCPv4 protocol. An address within each delegated prefix will be assigned, and the prefixes will be announced through IPv6 Router Advertisement if `IPv6SendRA=` is enabled. This behaviour can be configured in the [DHCPPrefixDelegation] section. Defaults to disabled.

Added in version 250.

## `IPv6MTUBytes=`

Configures IPv6 maximum transmission unit (MTU). An integer greater than or equal to 1280 bytes. When unset, the kernel's default will be used.

Added in version 239.

## `MPLSRouting=`

Control whether Multi-protocol Label Switching (MPLS) routing is enabled on this interface. This configures `/proc/sys/net/mpls/conf/INTERFACE/input`. Takes a boolean. Defaults to unset, and the kernel's default will be used.

Note, `systemd-networkd` does *not* load any required kernel modules for MPLS. To enable the feature, `mpls_router` kernel module must be loaded before `systemd-networkd.service` is started. Consider adding the kernel module to [modules-load.d(5)](../modules-load.d.5.md).

Added in version 258.

## `KeepMaster=`

Takes a boolean value. When enabled, the current master interface index will not be changed, and `BatmanAdvanced=`, `Bond=`, `Bridge=`, and `VRF=` settings are ignored. This may be useful when a netdev with a master interface is created by another program, e.g. [systemd-nspawn(1)](../systemd-nspawn.1.md). Defaults to false.

Added in version 250.

## `BatmanAdvanced=`, `Bond=`, `Bridge=`, `VRF=`

The name of the B.A.T.M.A.N. Advanced, bond, bridge, or VRF interface to add the link to. See [systemd.netdev(5)](../systemd.netdev.5.md).

Added in version 211.

## `IPoIB=`, `IPVLAN=`, `IPVTAP=`, `MACsec=`, `MACVLAN=`, `MACVTAP=`, `Tunnel=`, `VLAN=`, `VXLAN=`, `Xfrm=`

Takes a space-separated list of stacked netdevs to be created on the interface. See [systemd.netdev(5)](../systemd.netdev.5.md). This option may be specified more than once. If an empty string is specified, previous assignments for all netdev types are cleared.

Added in version 211.

## `ActiveSlave=`

Takes a boolean. Specifies the new active slave. The `ActiveSlave=` option is only valid for following modes: `active-backup`, `balance-alb`, and `balance-tlb`. Defaults to false.

Added in version 235.

## `PrimarySlave=`

Takes a boolean. Specifies which slave is the primary device. The specified device will always be the active slave while it is available. Only when the primary is off-line will alternate devices be used. This is useful when one slave is preferred over another, e.g. when one slave has higher throughput than another. The `PrimarySlave=` option is only valid for following modes: `active-backup`, `balance-alb`, and `balance-tlb`. Defaults to false.

Added in version 235.

## `ConfigureWithoutCarrier=`

Takes a boolean. Allows `systemd-networkd` to configure a specific link even if it has no carrier. Defaults to false. If enabled, and the `IgnoreCarrierLoss=` setting is not explicitly set, then it is enabled as well.

With this enabled, to make the interface enter the `configured` state, which is required to make `systemd-networkd-wait-online` work properly for the interface, all dynamic address configuration mechanisms like `DHCP=` and `IPv6AcceptRA=` (which is enabled by default in most cases) need to be disabled. Also, `DuplicateAddressDetection=` (which is enabled by default for IPv4 link-local addresses and all IPv6 addresses) needs to be disabled for all static address configurations. Otherwise, without carrier, the interface will be stuck in the `configuring` state, and `systemd-networkd-wait-online` for the interface will timeout. Also, it is recommended to set `RequiredForOnline=no-carrier` to make `systemd-networkd-wait-online` work for the interface.

Added in version 235.

## `IgnoreCarrierLoss=`

Takes a boolean or a timespan. When true, `systemd-networkd` retains both the static and dynamic configuration of the interface even if its carrier is lost. When false, `systemd-networkd` drops both the static and dynamic configuration of the interface. When a timespan is specified, `systemd-networkd` waits for the specified timespan, and ignores the carrier loss if the link regain its carrier within the timespan. Setting 0 seconds is equivalent to `no`, and `infinite` is equivalent to `yes`.

Setting a finite timespan may be useful when e.g. in the following cases:

- A wireless interface connecting to a network which has multiple access points with the same SSID.
- Enslaving a wireless interface to a bond interface, which may disconnect from the connected access point and causes its carrier to be lost.
- The driver of the interface resets when the MTU is changed.

When `Bond=` is specified to a wireless interface, defaults to 3 seconds. When the DHCPv4 client is enabled and `UseMTU=` in the [DHCPv4] section enabled, defaults to 5 seconds. Otherwise, defaults to the value specified with `ConfigureWithoutCarrier=`. When `ActivationPolicy=` is set to `always-up`, this is forced to `yes`, and ignored any user specified values.

Added in version 242.

## `KeepConfiguration=`

Takes a boolean or one of `static`, `dynamic-on-stop`, and `dynamic`. When `static`, `systemd-networkd` will not drop statically configured addresses and routes on starting up process. When `dynamic-on-stop`, the dynamically configured addresses and routes, such as DHCPv4, DHCPv6, SLAAC, and IPv4 link-local address, will not be dropped when `systemd-networkd` is being stopped. When `dynamic`, the dynamically configured addresses and routes will never be dropped, and the lifetime of DHCPv4 leases will be ignored. This is contrary to the DHCP specification, but may be the best choice if, e.g., the root filesystem relies on this connection. The setting `dynamic` implies `dynamic-on-stop`, and `yes` implies `dynamic` and `static`. Defaults to `dynamic-on-stop` when `systemd-networkd` is running in initrd, `yes` when the root filesystem is a network filesystem, and `no` otherwise.

Added in version 257.
