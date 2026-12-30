---
title: "systemd.resource-control(5): Options: Device Access"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.resource-control.html#Device%20Access"
license: "LGPL-2.1-or-later"
summary: "Resource control unit settings"
part_of: "systemd.resource-control.5/options.md"
---

# systemd.resource-control(5): Options: Device Access

## `DeviceAllow=`

Control access to specific device nodes by the executed processes. Takes two space-separated strings: a device node specifier followed by a combination of `r`, `w`, `m` to control *r*eading, *w*riting, or creation of the specific device nodes by the unit (*m*knod), respectively. This functionality is implemented using eBPF filtering.

When access to *all* physical devices should be disallowed, `PrivateDevices=` may be used instead. See [systemd.exec(5)](../../systemd.exec.5.md).

The device node specifier is either a path to a device node in the file system, starting with `/dev/`, or a string starting with either `char-` or `block-` followed by a device group name, as listed in `/proc/devices`. The latter is useful to allow-list all current and future devices belonging to a specific device group at once. The device group is matched according to filename globbing rules, you may hence use the `*` and `?` wildcards. (Note that such globbing wildcards are not available for device node path specifications!) In order to match device nodes by numeric major/minor, use device node paths in the `/dev/char/` and `/dev/block/` directories. However, matching devices by major/minor is generally not recommended as assignments are neither stable nor portable between systems or different kernel versions.

Examples: `/dev/sda5` is a path to a device node, referring to an ATA or SCSI block device. `char-pts` and `char-alsa` are specifiers for all pseudo TTYs and all ALSA sound devices, respectively. `char-cpu/*` is a specifier matching all CPU related device groups.

Note that allow lists defined this way should only reference device groups which are resolvable at the time the unit is started. Any device groups not resolvable then are not added to the device allow list. In order to work around this limitation, consider extending service units with a pair of `After=modprobe@xyz.service` and `Wants=modprobe@xyz.service` lines that load the necessary kernel module implementing the device group if missing. Example:

```
…
[Unit]
Wants=modprobe@loop.service
After=modprobe@loop.service

[Service]
DeviceAllow=block-loop
DeviceAllow=/dev/loop-control
…
```

This option cannot be bypassed by prefixing `+` to the executable path in the service unit, as it applies to the whole control group.

Added in version 208.

## `DevicePolicy=auto|closed|strict`

Control the policy for allowing device access:

- `strict`

  means to only allow types of access that are explicitly specified.

  Added in version 208.

- `closed`

  in addition, allows access to standard pseudo devices including `/dev/null`, `/dev/zero`, `/dev/full`, `/dev/random`, and `/dev/urandom`.

  Added in version 208.

- `auto`

  in addition, allows access to all devices if no explicit `DeviceAllow=` is present. This is the default.

  Added in version 208.

This option cannot be bypassed by prefixing `+` to the executable path in the service unit, as it applies to the whole control group.

Added in version 208.
