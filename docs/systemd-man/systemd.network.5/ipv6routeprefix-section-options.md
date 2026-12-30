---
title: "systemd.network(5): [IPv6RoutePrefix] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.network.html#%5BIPv6RoutePrefix%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Network configuration"
part_of: "systemd.network.5.md"
---

# systemd.network(5): [IPv6RoutePrefix] Section Options

One or more [IPv6RoutePrefix] sections contain the IPv6 prefix routes that are announced via Router Advertisements. See [RFC 4191](https://tools.ietf.org/html/rfc4191) for further details.

## `Route=`

The IPv6 route that is to be distributed to hosts. Similarly to configuring static IPv6 routes, the setting is configured as an IPv6 prefix routes and its prefix route length, separated by a `/` character. Use multiple [IPv6RoutePrefix] sections to configure multiple IPv6 prefix routes.

Added in version 244.

## `LifetimeSec=`

Lifetime for the route prefix measured in seconds. `LifetimeSec=` defaults to 3600 seconds (one hour).

Added in version 244.

## `Preference=`

Specifies the preference of the route option. Takes one of `high`, `medium`, or `low`. Defaults to `medium`.

Added in version 258.
