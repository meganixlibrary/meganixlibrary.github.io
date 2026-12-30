---
title: "systemd.exec(5): Sandboxing: ProtectControlGroups="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.exec.html#ProtectControlGroups="
license: "LGPL-2.1-or-later"
summary: "Execution environment configuration"
part_of: "systemd.exec.5/sandboxing.md"
---

# systemd.exec(5): Sandboxing: ProtectControlGroups=

Takes a boolean argument or the special values `private` or `strict`. If true, the Linux Control Groups ([cgroups(7)](https://man7.org/linux/man-pages/man7/cgroups.7.html)) hierarchies accessible through `/sys/fs/cgroup/` will be made read-only to all processes of the unit. If set to `private`, the unit will run in a cgroup namespace with a private writable mount of `/sys/fs/cgroup/`. If set to `strict`, the unit will run in a cgroup namespace with a private read-only mount of `/sys/fs/cgroup/`. Defaults to off. If `ProtectControlGroups=` is set, `MountAPIVFS=yes` is implied. Note `private` and `strict` are downgraded to false and true respectively unless the system is using the unified control group hierarchy and the kernel supports cgroup namespaces.

Except for container managers no services should require write access to the control groups hierarchies; it is hence recommended to set `ProtectControlGroups=` to true or `strict` for most services. For this setting the same restrictions regarding mount propagation and privileges apply as for `ReadOnlyPaths=` and related settings, see above.

This option is only available for system services and is not supported for services running in per-user instances of the service manager.

Added in version 232.
