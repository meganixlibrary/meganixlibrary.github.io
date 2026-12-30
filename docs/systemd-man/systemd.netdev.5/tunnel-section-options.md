---
title: "systemd.netdev(5): [Tunnel] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.netdev.html#%5BTunnel%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Virtual Network Device configuration"
part_of: "systemd.netdev.5.md"
---

# systemd.netdev(5): [Tunnel] Section Options

The [Tunnel] section only applies for netdevs of kind `ipip`, `sit`, `gre`, `gretap`, `ip6gre`, `ip6gretap`, `vti`, `vti6`, `ip6tnl`, and `erspan` and accepts the following keys:

## `External=`

Takes a boolean value. When true, then the tunnel is externally controlled, which is also known as collect metadata mode, and most settings below like `Local=` or `Remote=` are ignored. This implies `Independent=`. Defaults to false.

Added in version 251.

## `Local=`

A static local address for tunneled packets. It must be an address on another interface of this host, or one of the special values `any`, `ipv4_link_local`, `ipv6_link_local`, `dhcp4`, `dhcp6`, `dhcp_pd`, and `slaac`. If one of the special values except for `any` is specified, an address which matches the corresponding type on the underlying interface will be used. Defaults to `any`.

Added in version 215.

## `Remote=`

The remote endpoint of the tunnel. Takes an IP address or the special value `any`.

Added in version 215.

## `TOS=`

The Type Of Service byte value for a tunnel interface. For details about the TOS, see the [Type of Service in the Internet Protocol Suite](http://tools.ietf.org/html/rfc1349) document.

Added in version 215.

## `TTL=`

A fixed Time To Live N on tunneled packets. N is a number in the range 1…255. 0 is a special value meaning that packets inherit the TTL value. The default value for IPv4 tunnels is 0 (inherit). The default value for IPv6 tunnels is 64.

Added in version 215.

## `DiscoverPathMTU=`

Takes a boolean. When true, enables Path MTU Discovery on the tunnel. When `IgnoreDontFragment=` is enabled, defaults to false. Otherwise, defaults to true.

Added in version 215.

## `IgnoreDontFragment=`

Takes a boolean. When true, enables IPv4 Don't Fragment (DF) suppression on the tunnel. Defaults to false. Note that if `IgnoreDontFragment=` is set to true, `DiscoverPathMTU=` cannot be set to true. Only applicable to GRE, GRETAP, and ERSPAN tunnels.

Added in version 254.

## `IPv6FlowLabel=`

Configures the 20-bit flow label (see [RFC 6437](https://tools.ietf.org/html/rfc6437)) field in the IPv6 header (see [RFC 2460](https://tools.ietf.org/html/rfc2460)), which is used by a node to label packets of a flow. It is only used for IPv6 tunnels. A flow label of zero is used to indicate packets that have not been labeled. It can be configured to a value in the range 0…0xFFFFF, or be set to `inherit`, in which case the original flowlabel is used.

Added in version 223.

## `CopyDSCP=`

Takes a boolean. When true, the Differentiated Service Code Point (DSCP) field will be copied to the inner header from outer header during the decapsulation of an IPv6 tunnel packet. DSCP is a field in an IP packet that enables different levels of service to be assigned to network traffic. Defaults to `no`.

Added in version 223.

## `EncapsulationLimit=`

The Tunnel Encapsulation Limit option specifies how many additional levels of encapsulation are permitted to be prepended to the packet. For example, a Tunnel Encapsulation Limit option containing a limit value of zero means that a packet carrying that option may not enter another tunnel before exiting the current tunnel. (see [RFC 2473](https://tools.ietf.org/html/rfc2473#section-4.1.1)). The valid range is 0…255 and `none`. Defaults to 4.

Added in version 226.

## `Key=`

The `Key=` parameter specifies the same key to use in both directions (`InputKey=` and `OutputKey=`). The `Key=` is either a number or an IPv4 address-like dotted quad. It is used as mark-configured SAD/SPD entry as part of the lookup key (both in data and control path) in IP XFRM (framework used to implement IPsec protocol). See [ip-xfrm — transform configuration](https://man7.org/linux/man-pages/man8/ip-xfrm.8.html) for details. It is only used for VTI/VTI6, GRE, GRETAP, and ERSPAN tunnels.

Added in version 231.

## `InputKey=`

The `InputKey=` parameter specifies the key to use for input. The format is same as `Key=`. It is only used for VTI/VTI6, GRE, GRETAP, and ERSPAN tunnels.

Added in version 231.

## `OutputKey=`

The `OutputKey=` parameter specifies the key to use for output. The format is same as `Key=`. It is only used for VTI/VTI6, GRE, GRETAP, and ERSPAN tunnels.

Added in version 231.

## `Mode=`

Specifies the tunnel mode. Acceptable values depend on the tunnel kind.

**Table 2. Supported tunnel modes**

| Kind | Mode | Description |
| --- | --- | --- |
| `ipip` | `ipip` | IPv4 over IPv4 (default) |
| `ipip` | `any` | both IPv4 and IPv6 over IPv4 |
| `sit` | `ipip` | IPv4 over IPv4 |
| `sit` | `ip6ip` | IPv6 over IPv4 (default) |
| `sit` | `any` | both IPv4 and IPv6 over IPv4 |
| `ip6tnl` | `ipip6` | IPv4 over IPv6 |
| `ip6tnl` | `ip6ip6` | IPv6 over IPv6 |
| `ip6tnl` | `any` | both IPv4 and IPv6 over IPv6 (default) |

Added in version 219.

## `Independent=`

Takes a boolean. When false (the default), the tunnel is always created over some network device, and a .network file that requests this tunnel using `Tunnel=` is required for the tunnel to be created. When true, the tunnel is created independently of any network as "tunnel@NONE".

Added in version 235.

## `AssignToLoopback=`

Takes a boolean. If set to `yes`, the loopback interface `lo` is used as the underlying device of the tunnel interface. Defaults to `no`.

Added in version 243.

## `AllowLocalRemote=`

Takes a boolean. When true allows tunnel traffic on `ip6tnl` devices where the remote endpoint is a local host address. When unset, the kernel's default will be used.

Added in version 237.

## `FooOverUDP=`

Takes a boolean. Specifies whether `FooOverUDP=` tunnel is to be configured. Defaults to false. This takes effects only for IPIP, SIT, GRE, and GRETAP tunnels. For more detail information see [Foo over UDP](https://lwn.net/Articles/614348)

Added in version 240.

## `FOUDestinationPort=`

This setting specifies the UDP destination port for encapsulation. This field is mandatory when `FooOverUDP=yes`, and is not set by default.

Added in version 240.

## `FOUSourcePort=`

This setting specifies the UDP source port for encapsulation. Defaults to `0` — that is, the source port for packets is left to the network stack to decide.

Added in version 240.

## `Encapsulation=`

Accepts the same key as in the [FooOverUDP] section.

Added in version 240.

## `IPv6RapidDeploymentPrefix=`

Reconfigure the tunnel for [IPv6 Rapid Deployment](https://tools.ietf.org/html/rfc5569), also known as 6rd. The value is an ISP-specific IPv6 prefix with a non-zero length. Only applicable to SIT tunnels.

Added in version 240.

## `ISATAP=`

Takes a boolean. If set, configures the tunnel as Intra-Site Automatic Tunnel Addressing Protocol (ISATAP) tunnel. Only applicable to SIT tunnels. When unset, the kernel's default will be used.

Added in version 240.

## `SerializeTunneledPackets=`

Takes a boolean. If set to yes, then packets are serialized. Only applies for GRE, GRETAP, and ERSPAN tunnels. When unset, the kernel's default will be used.

Added in version 240.

## `ERSPANVersion=`

Specifies the ERSPAN version number. Takes 0 for version 0 (a.k.a. type I), 1 for version 1 (a.k.a. type II), or 2 for version 2 (a.k.a. type III). Defaults to 1.

Added in version 252.

## `ERSPANIndex=`

Specifies the ERSPAN v1 index field for the interface. Takes an integer in the range 0…1048575, which is associated with the ERSPAN traffic's source port and direction. Only used when `ERSPANVersion=1`. Defaults to 0.

Added in version 240.

## `ERSPANDirection=`

Specifies the ERSPAN v2 mirrored traffic's direction. Takes `ingress` or `egress`. Only used when `ERSPANVersion=2`. Defaults to `ingress`.

Added in version 252.

## `ERSPANHardwareId=`

Specifies a unique identifier of the ERSPAN v2 engine. Takes an integer in the range 0…63. Only used when `ERSPANVersion=2`. Defaults to 0.

Added in version 252.
