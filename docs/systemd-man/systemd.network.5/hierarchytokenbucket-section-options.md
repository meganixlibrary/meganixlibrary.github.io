---
title: "systemd.network(5): [HierarchyTokenBucket] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.network.html#%5BHierarchyTokenBucket%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Network configuration"
part_of: "systemd.network.5.md"
---

# systemd.network(5): [HierarchyTokenBucket] Section Options

The [HierarchyTokenBucket] section manages the queueing discipline (qdisc) of hierarchy token bucket (htb).

## `Parent=`

Configures the parent Queueing Discipline (qdisc). Takes one of `root`, `clsact`, `ingress` or a class identifier. The class identifier is specified as the major and minor numbers in hexadecimal in the range 0x1–0xffff separated with a colon (`major:minor`). Defaults to `root`.

## `Handle=`

Configures the major number of unique identifier of the qdisc, known as the handle. Takes a hexadecimal number in the range 0x1–0xffff. Defaults to unset.

## `DefaultClass=`

Takes the minor id in hexadecimal of the default class. Unclassified traffic gets sent to the class. Defaults to unset.

Added in version 246.

## `RateToQuantum=`

Takes an unsigned integer. The DRR quantums are calculated by dividing the value configured in `Rate=` by `RateToQuantum=`.

Added in version 246.
