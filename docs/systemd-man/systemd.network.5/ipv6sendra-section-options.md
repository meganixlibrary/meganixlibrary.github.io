---
title: "systemd.network(5): [IPv6SendRA] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.network.html#%5BIPv6SendRA%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Network configuration"
part_of: "systemd.network.5.md"
---

# systemd.network(5): [IPv6SendRA] Section Options

The [IPv6SendRA] section contains settings for sending IPv6 Router Advertisements and whether to act as a router, if enabled via the `IPv6SendRA=` option described above. IPv6 network prefixes or routes are defined with one or more [IPv6Prefix] or [IPv6RoutePrefix] sections.

## `Managed=`, `OtherInformation=`

Takes a boolean. Controls whether a DHCPv6 server is used to acquire IPv6 addresses on the network link when `Managed=` is set to `true` or if only additional network information can be obtained via DHCPv6 for the network link when `OtherInformation=` is set to `true`. Both settings default to `false`, which means that a DHCPv6 server is not being used.

Added in version 235.

## `RouterLifetimeSec=`

Takes a timespan. Configures the IPv6 router lifetime in seconds. The value must be 0 seconds, or between 4 seconds and 9000 seconds. When set to 0, the host is not acting as a router. Defaults to 1800 seconds (30 minutes).

Added in version 235.

## `ReachableTimeSec=`

Configures the time, used in the Neighbor Unreachability Detection algorithm, for which clients can assume a neighbor is reachable after having received a reachability confirmation. Takes a time span in the range 0…4294967295 ms. When 0, clients will handle it as if the value was not specified. Defaults to 0.

Added in version 256.

## `RetransmitSec=`

Configures the time, used in the Neighbor Unreachability Detection algorithm, for which clients can use as retransmit time on address resolution and the Neighbor Unreachability Detection algorithm. Takes a time span in the range 0…4294967295 ms. When 0, clients will handle it as if the value wasn't specified. Defaults to 0.

Added in version 255.

## `RouterPreference=`

Configures IPv6 router preference if `RouterLifetimeSec=` is non-zero. Valid values are `high`, `medium` and `low`, with `normal` and `default` added as synonyms for `medium` just to make configuration easier. See [RFC 4191](https://tools.ietf.org/html/rfc4191) for details. Defaults to `medium`.

Added in version 235.

## `HopLimit=`

Configures hop limit. Takes an integer in the range 0…255. See also `IPv6HopLimit=`.

Added in version 255.

## `UplinkInterface=`

Specifies the name or the index of the uplink interface, or one of the special values `:none` and `:auto`. When emitting DNS servers or search domains is enabled but no servers are specified, the servers configured in the uplink interface will be emitted. When `:auto`, the value specified to the same setting in the [DHCPPrefixDelegation] section will be used if `DHCPPrefixDelegation=` is enabled, otherwise the link which has a default gateway with the highest priority will be automatically selected. When `:none`, no uplink interface will be selected. Defaults to `:auto`.

Added in version 250.

## `EmitDNS=`, `DNS=`

`DNS=` specifies a list of recursive DNS server IPv6 addresses that are distributed via Router Advertisement messages when `EmitDNS=` is true. `DNS=` also takes special value `_link_local`; in that case the IPv6 link-local address is distributed. If `DNS=` is empty, DNS servers are read from the [Network] section. If the [Network] section does not contain any DNS servers either, DNS servers from the uplink interface specified in `UplinkInterface=` will be used. When `EmitDNS=` is false, no DNS server information is sent in Router Advertisement messages. `EmitDNS=` defaults to true.

Added in version 235.

## `EmitDomains=`, `Domains=`

A list of DNS search domains distributed via Router Advertisement messages when `EmitDomains=` is true. If `Domains=` is empty, DNS search domains are read from the [Network] section. If the [Network] section does not contain any DNS search domains either, DNS search domains from the uplink interface specified in `UplinkInterface=` will be used. When `EmitDomains=` is false, no DNS search domain information is sent in Router Advertisement messages. `EmitDomains=` defaults to true.

Added in version 235.

## `DNSLifetimeSec=`

Lifetime in seconds for the DNS server addresses listed in `DNS=` and search domains listed in `Domains=`. Defaults to 3600 seconds (one hour).

Added in version 235.

## `HomeAgent=`

Takes a boolean. Specifies that IPv6 router advertisements indicate to hosts that the router acts as a Home Agent and includes a Home Agent option. Defaults to false. See [RFC 6275](https://tools.ietf.org/html/rfc6275) for further details.

Added in version 255.

## `HomeAgentLifetimeSec=`

Takes a timespan. Specifies the lifetime of the Home Agent. An integer, the default unit is seconds, in the range 1…65535. Defaults to the value set to `RouterLifetimeSec=`.

Added in version 255.

## `HomeAgentPreference=`

Configures IPv6 Home Agent preference. Takes an integer in the range 0…65535. Defaults to 0.

Added in version 255.
