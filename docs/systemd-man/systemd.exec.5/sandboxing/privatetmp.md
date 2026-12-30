---
title: "systemd.exec(5): Sandboxing: PrivateTmp="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.exec.html#PrivateTmp="
license: "LGPL-2.1-or-later"
summary: "Execution environment configuration"
part_of: "systemd.exec.5/sandboxing.md"
---

# systemd.exec(5): Sandboxing: PrivateTmp=

Takes a boolean argument, or `disconnected`. If enabled, a new file system namespace will be set up for the executed processes, and `/tmp/` and `/var/tmp/` directories inside it are not shared with processes outside of the namespace, plus all temporary files created by a service in these directories will be removed after the service is stopped. For this setting, the same restrictions regarding mount propagation and privileges apply as for `ReadOnlyPaths=` and related calls, see above. This setting is useful to secure access to temporary files of the process, but makes sharing between processes via `/tmp/` or `/var/tmp/` impossible. If `DynamicUser=` is enabled, `disconnected` is implied. Otherwise, defaults to false.

If `true`, the backing storage of the private temporary directories will remain on the host's `/tmp/` and `/var/tmp/` directories. It is possible to run two or more units within the same private `/tmp/` and `/var/tmp/` namespace by using the `JoinsNamespaceOf=` directive, see [systemd.unit(5)](../../systemd.unit.5.md) for details. This has the side effect of adding `Wants=` and `After=` dependencies on all mount units necessary to access `/tmp/` and `/var/tmp/` on the host. Moreover, an implicit `After=` ordering on [systemd-tmpfiles-setup.service(8)](../../systemd-tmpfiles.8.md) is added.

If `disconnected`, the directories will be backed by a completely new tmpfs instance, meaning that the storage is fully disconnected from the host namespace. The tmpfs instance does not shared with other units even if the `JoinsNamespaceOf=` directive is used. If `DefaultDependencies=no` is specified, `RequiresMountsFor=/WantsMountsFor=` for `/var/` is not specified, and `RootDirectory=/RootImage=` is not specified, then a new tmpfs is mounted *only* on `/tmp/`, hence the host's `/var/tmp` is still accessible from the unit. In that case, `$TMPDIR` environment variable is set to `/tmp` to suggest the processes in the unit to use `/tmp/`. This automatically adds `WantsMountsFor=/var/` dependency, unless `DefaultDependencies=no` and/or `RootDirectory=/RootImage=` are specified.

**Table 3. Summary for `PrivateTmp=disconnected`**

| Other Settings | tmpfs on /var/tmp/ | $TMPVAR | implied dependencies |
| --- | --- | --- | --- |
| (none) | yes | (unset) | `WantsMountsFor=/var/` |
| `RootDirectory=/RootImage=` | yes | (unset) | (none) |
| `DefaultDependency=no`, `RequiresMountsFor=/var/` | yes | (unset) | (none) |
| `DefaultDependency=no`, `WantsMountsFor=/var/` | yes | (unset) | (none) |
| `DefaultDependency=no` | no | `$TMPDIR=/tmp` | (none) |

Note that the implementation of this setting might be impossible (for example if mount namespaces are not available), and the unit should be written in a way that does not solely rely on this setting for security.

This option is only available for system services, or for services running in per-user instances of the service manager in which case `PrivateUsers=` is implicitly enabled (requires unprivileged user namespaces support to be enabled in the kernel via the `kernel.unprivileged_userns_clone=` sysctl).
