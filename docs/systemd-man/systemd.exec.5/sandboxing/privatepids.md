---
title: "systemd.exec(5): Sandboxing: PrivatePIDs="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.exec.html#PrivatePIDs="
license: "LGPL-2.1-or-later"
summary: "Execution environment configuration"
part_of: "systemd.exec.5/sandboxing.md"
---

# systemd.exec(5): Sandboxing: PrivatePIDs=

Takes a boolean argument. Defaults to false. If enabled, sets up a new PID namespace for the executed processes. Each executed process is now PID 1 - the init process - in the new namespace. `/proc/` is mounted such that only processes in the PID namespace are visible. If `PrivatePIDs=` is set, `MountAPIVFS=yes` is implied.

`PrivatePIDs=` is only supported for service units. This setting is not supported with `Type=forking` since the kernel will kill all processes in the PID namespace if the init process terminates.

This setting will be ignored if the kernel does not support PID namespaces.

Note unprivileged user services (i.e. a service run by the per-user instance of the service manager) will fail with `PrivatePIDs=yes` if `/proc/` is masked (i.e. `/proc/kmsg` is over-mounted with `tmpfs` like [systemd-nspawn(1)](../../systemd-nspawn.1.md) does). This is due to a kernel restriction not allowing unprivileged user namespaces to mount a less restrictive instance of `/proc/`.

Added in version 257.
