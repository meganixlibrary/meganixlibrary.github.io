---
title: "systemd.resource-control(5): Options: Coredump Control"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.resource-control.html#Coredump%20Control"
license: "LGPL-2.1-or-later"
summary: "Resource control unit settings"
part_of: "systemd.resource-control.5/options.md"
---

# systemd.resource-control(5): Options: Coredump Control

## `CoredumpReceive=`

Takes a boolean argument. This setting is used to enable coredump forwarding for containers that belong to this unit's cgroup. Units with `CoredumpReceive=yes` must also be configured with `Delegate=yes`. Defaults to false.

When `systemd-coredump` is handling a coredump for a process from a container, if the container's leader process is a descendant of a cgroup with `CoredumpReceive=yes` and `Delegate=yes`, then `systemd-coredump` will attempt to forward the coredump to `systemd-coredump` within the container. See also [systemd-coredump(8)](../../systemd-coredump.8.md).

Added in version 255.
