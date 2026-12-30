---
title: "systemd.network(5): [IPv6Prefix] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.network.html#%5BIPv6Prefix%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Network configuration"
part_of: "systemd.network.5.md"
---

# systemd.network(5): [IPv6Prefix] Section Options

One or more [IPv6Prefix] sections contain the IPv6 prefixes that are announced via Router Advertisements. See [RFC 4861](https://tools.ietf.org/html/rfc4861) for further details.

## `AddressAutoconfiguration=`, `OnLink=`

Takes a boolean to specify whether IPv6 addresses can be autoconfigured with this prefix and whether the prefix can be used for onlink determination. Both settings default to `true` in order to ease configuration.

Added in version 235.

## `Prefix=`

The IPv6 prefix that is to be distributed to hosts. Similarly to configuring static IPv6 addresses, the setting is configured as an IPv6 prefix and its prefix length, separated by a `/` character. Use multiple [IPv6Prefix] sections to configure multiple IPv6 prefixes since prefix lifetimes, address autoconfiguration and onlink status may differ from one prefix to another.

Added in version 235.

## `PreferredLifetimeSec=`, `ValidLifetimeSec=`

Preferred and valid lifetimes for the prefix measured in seconds. `PreferredLifetimeSec=` defaults to 1800 seconds (30 minutes) and `ValidLifetimeSec=` defaults to 3600 seconds (one hour).

Added in version 235.

## `Assign=`

Takes a boolean. When true, adds an address from the prefix. Default to false.

Added in version 246.

## `Token=`

Specifies an optional address generation mode for assigning an address in each prefix. This accepts the same syntax as `Token=` in the [IPv6AcceptRA] section. If `Assign=` is set to false, then this setting will be ignored. Defaults to unset, which means the EUI-64 algorithm will be used.

Added in version 250.

## `RouteMetric=`

The metric of the prefix route. Takes an unsigned integer in the range 0…4294967295. When unset or set to 0, the kernel's default value is used. This setting is ignored when `Assign=` is false.

Added in version 249.
