---
title: "systemd.network(5): [NextHop] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.network.html#%5BNextHop%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Network configuration"
part_of: "systemd.network.5.md"
---

# systemd.network(5): [NextHop] Section Options

The [NextHop] section is used to manipulate entries in the kernel's "nexthop" tables. The [NextHop] section accepts the following settings. Specify several [NextHop] sections to configure several hops.

## `Id=`

The id of the next hop. Takes an integer in the range 1…4294967295. This is mandatory if `ManageForeignNextHops=no` is specified in [networkd.conf(5)](../networkd.conf.5.md). Otherwise, if unspecified, an unused ID will be automatically picked.

Added in version 244.

## `Gateway=`

As in the [Network] section.

Added in version 244.

## `Family=`

Takes one of the special values `ipv4` or `ipv6`. By default, the family is determined by the address specified in `Gateway=`. If `Gateway=` is not specified, then defaults to `ipv4`.

Added in version 248.

## `OnLink=`

Takes a boolean. If set to true, the kernel does not have to check if the gateway is reachable directly by the current machine (i.e., attached to the local network), so that we can insert the nexthop in the kernel table without it being complained about. Defaults to `no`.

Added in version 248.

## `Blackhole=`

Takes a boolean. If enabled, packets to the corresponding routes are discarded silently, and `Gateway=` cannot be specified. Defaults to `no`.

Added in version 248.

## `Group=`

Takes a whitespace separated list of nexthop IDs. Each ID must be in the range 1…4294967295. Optionally, each nexthop ID can take a weight after a colon (`id[:weight]`). The weight must be in the range 1…255. If the weight is not specified, then it is assumed that the weight is 1. This setting cannot be specified with `Gateway=`, `Family=`, `Blackhole=`. This setting can be specified multiple times. If an empty string is assigned, then the all previous assignments are cleared. Defaults to unset.

Added in version 249.
