---
title: "systemd.network(5): [QDisc] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.network.html#%5BQDisc%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Network configuration"
part_of: "systemd.network.5.md"
---

# systemd.network(5): [QDisc] Section Options

The [QDisc] section manages the traffic control queueing discipline (qdisc).

## `Parent=`

Specifies the parent Queueing Discipline (qdisc). Takes one of `clsact` or `ingress`. This is mandatory.

Added in version 244.

## `Handle=`

Configures the major number of unique identifier of the qdisc, known as the handle. Takes a hexadecimal number in the range 0x1–0xffff. Defaults to unset.
