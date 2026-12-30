---
title: "systemd.exec(5): Sandboxing: DelegateNamespaces="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.exec.html#DelegateNamespaces="
license: "LGPL-2.1-or-later"
summary: "Execution environment configuration"
part_of: "systemd.exec.5/sandboxing.md"
---

# systemd.exec(5): Sandboxing: DelegateNamespaces=

Delegates ownership of the given namespace types to the user namespace of the processes of this unit. For details about Linux namespaces, see [namespaces(7)](https://man7.org/linux/man-pages/man7/namespaces.7.html). Either takes a boolean argument, or a space-separated list of namespace type identifiers. If false (the default), the unit's processes' user namespace will not have ownership over any namespaces created during setup of the unit's sandboxed environment. If true, ownership of all namespace types (except for user namespaces, where the concept doesn't apply) created during setup of the unit's sandboxed environment is delegated to the unit's processes' user namespace. Otherwise, a space-separated list of namespace type identifiers must be specified, consisting of any combination of: `cgroup`, `ipc`, `net`, `mnt`, `pid`, and `uts`. All namespaces of the listed types will be owned by the unit's processes' user namespace if they are created during setup of the unit's sandboxed environment (allow-listing). By prepending the list with a single tilde character (`~`) the effect may be inverted: all namespaces of types not listed and created during setup of the unit's sandboxed environment will be owned by the unit's processes' user namespace (deny-listing). If the empty string is assigned, the default namespace ownership is applied, which is equivalent to false. This option may appear more than once, in which case the namespace types are merged by `OR`, or by `AND` if the lines are prefixed with `~` (see examples below). Internally, this setting controls the order in which namespaces are unshared by systemd. Namespace types that should be owned by the unit's processes' user namespace will be unshared after unsharing the user namespace. Internally, this setting controls the order in which namespaces are unshared. Delegated namespaces will be unshared after the user namespace is unshared. Other namespaces will be unshared before the user namespace is unshared.

Delegating any namespace with `DelegateNamespaces=` implies `PrivateUsers=self` unless `PrivateUsers=` is explicitly enabled already by the unit. Delegating a namespace does not imply that the namespace is unshared, that is done with the namespace specific unit setting such as `PrivateNetwork=` or `PrivateMounts=`.

Note that some namespace sandboxing options might entail mount namespace for private API VFS instances, such as `PrivatePIDs=`, `ProtectControlGroups=private/strict`, or `PrivateNetwork=`. If any of the mentioned options are enabled, mount namespace is implicitly delegated.

Added in version 258.
