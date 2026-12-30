---
title: "systemd.exec(5): Sandboxing: ProtectSystem="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.exec.html#ProtectSystem="
license: "LGPL-2.1-or-later"
summary: "Execution environment configuration"
part_of: "systemd.exec.5/sandboxing.md"
---

# systemd.exec(5): Sandboxing: ProtectSystem=

Takes a boolean argument or the special values `full` or `strict`. If true, mounts the `/usr/` and the boot loader directories (`/boot` and `/efi`) read-only for processes invoked by this unit. If set to `full`, the `/etc/` directory is mounted read-only, too. If set to `strict` the entire file system hierarchy is mounted read-only, except for the API file system subtrees `/dev/`, `/proc/` and `/sys/` (protect these directories using `PrivateDevices=`, `ProtectKernelTunables=`, `ProtectControlGroups=`). This setting ensures that any modification of the vendor-supplied operating system (and optionally its configuration, and local mounts) is prohibited for the service. It is recommended to enable this setting for all long-running services, unless they are involved with system updates or need to modify the operating system in other ways. If this option is used, `ReadWritePaths=` may be used to exclude specific directories from being made read-only. Similar, `StateDirectory=`, `LogsDirectory=`, … and related directory settings (see below) also exclude the specific directories from the effect of `ProtectSystem=`. This setting is implied if `DynamicUser=` is set. This setting cannot ensure protection in all cases. In general it has the same limitations as `ReadOnlyPaths=`, see below. Defaults to off.

Note that if `ProtectSystem=` is set to `strict` and `PrivateTmp=` is enabled, then `/tmp/` and `/var/tmp/` will be writable.

Added in version 214.
