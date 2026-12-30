---
title: "systemd.network(5): [ControlledDelay] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.network.html#%5BControlledDelay%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Network configuration"
part_of: "systemd.network.5.md"
---

# systemd.network(5): [ControlledDelay] Section Options

The [ControlledDelay] section manages the queueing discipline (qdisc) of controlled delay (CoDel).

## `Parent=`

Configures the parent Queueing Discipline (qdisc). Takes one of `root`, `clsact`, `ingress` or a class identifier. The class identifier is specified as the major and minor numbers in hexadecimal in the range 0x1–0xffff separated with a colon (`major:minor`). Defaults to `root`.

## `Handle=`

Configures the major number of unique identifier of the qdisc, known as the handle. Takes a hexadecimal number in the range 0x1–0xffff. Defaults to unset.

## `PacketLimit=`

Specifies the hard limit on the queue size in number of packets. When this limit is reached, incoming packets are dropped. An unsigned integer in the range 0…4294967294. Defaults to unset and kernel's default is used.

Added in version 245.

## `TargetSec=`

Takes a timespan. Specifies the acceptable minimum standing/persistent queue delay. Defaults to unset and kernel's default is used.

Added in version 245.

## `IntervalSec=`

Takes a timespan. This is used to ensure that the measured minimum delay does not become too stale. Defaults to unset and kernel's default is used.

Added in version 245.

## `ECN=`

Takes a boolean. This can be used to mark packets instead of dropping them. Defaults to unset and kernel's default is used.

Added in version 245.

## `CEThresholdSec=`

Takes a timespan. This sets a threshold above which all packets are marked with ECN Congestion Experienced (CE). Defaults to unset and kernel's default is used.

Added in version 245.
