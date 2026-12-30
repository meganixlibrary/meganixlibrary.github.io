---
title: "systemd.exec(5): Implicit Dependencies"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.exec.html#Implicit%20Dependencies"
license: "LGPL-2.1-or-later"
summary: "Execution environment configuration"
part_of: "systemd.exec.5.md"
---

# systemd.exec(5): Implicit Dependencies

A few execution parameters result in additional, automatic dependencies to be added:

- Units with `WorkingDirectory=`, `RootDirectory=`, `RootImage=`, `RuntimeDirectory=`, `StateDirectory=`, `CacheDirectory=`, `LogsDirectory=` or `ConfigurationDirectory=` set automatically gain dependencies of type `Requires=` and `After=` on all mount units required to access the specified paths. This is equivalent to having them listed explicitly in `RequiresMountsFor=`.
- Units with `PrivateTmp=yes` automatically gain dependencies of type `Wants=` and `After=` on all mounts required to access `/tmp/` and `/var/tmp/` and an automatic `After=` dependency on [systemd-tmpfiles-setup.service(8)](../systemd-tmpfiles.8.md), unless `DefaultDependencies=no` is specified. If `DefaultDependencies=no` is specified, and a `RequiresMountsFor=/tmp/`, `WantsMountsFor=/tmp/`, `After=tmp.mount`, or `RootDirectory=`/`RootImage=` are not specified, `PrivateTmp=yes` is converted to `PrivateTmp=disconnected`.
- Units with `PrivateTmp=disconnected` automatically gain dependencies of type `Wants=` and `After=` on the mount required to access `/var/`, unless `DefaultDependencies=no` and/or `RootDirectory=`/`RootImage=` are specified. If `DefaultDependencies=no` is specified, and a `RequiresMountsFor=/var/`, `WantsMountsFor=/var/`, `After=var.mount`, `RootDirectory=`/`RootImage=` are not specified, the private mount on `/tmp/` is reused for `/var/tmp/` by setting `$TMPDIR` appropriately.
- Units whose standard output or error output is connected to `journal` or `kmsg` (or their combinations with console output, see below) automatically acquire dependencies of type `After=` on `systemd-journald.socket`.
- Units using `LogNamespace=` will automatically gain ordering and requirement dependencies on the two socket units associated with `systemd-journald@.service` instances.
