---
title: "systemd-nspawn(1): Options: User Namespacing Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-nspawn.html#User%20Namespacing%20Options"
license: "LGPL-2.1-or-later"
summary: "Spawn a command or OS in a lightweight container"
part_of: "systemd-nspawn.1/options.md"
---

# systemd-nspawn(1): Options: User Namespacing Options

## `--private-users=`

Controls user namespacing. If enabled, the container will run with its own private set of UNIX user and group ids (UIDs and GIDs). This involves mapping the private UIDs/GIDs used in the container (starting with the container's root user 0 and up) to a range of UIDs/GIDs on the host that are not used for other purposes (usually in the range beyond the host's UID/GID 65536). The parameter may be specified as follows:

1. If one or two colon-separated numbers are specified, user namespacing is turned on. The first parameter specifies the first host UID/GID to assign to the container, the second parameter specifies the number of host UIDs/GIDs to assign to the container. If the second parameter is omitted, 65536 UIDs/GIDs are assigned.
2. If the parameter is `yes`, user namespacing is turned on. The UID/GID range to use is determined automatically from the file ownership of the root directory of the container's directory tree. To use this option, make sure to prepare the directory tree in advance, and ensure that all files and directories in it are owned by UIDs/GIDs in the range you'd like to use. Also, make sure that used file ACLs exclusively reference UIDs/GIDs in the appropriate range. In this mode, the number of UIDs/GIDs assigned to the container is 65536, and the owner UID/GID of the root directory must be a multiple of 65536.
3. The special value `pick` turns on user namespacing. In this case the UID/GID range is automatically chosen. As first step, the file owner UID/GID of the root directory of the container's directory tree is read, and it is checked that no other container is currently using it. If this check is successful, the UID/GID range determined this way is used, similarly to the behavior if `yes` is specified. If the check is not successful (and thus the UID/GID range indicated in the root directory's file owner is already used elsewhere) a new – currently unused – UID/GID range of 65536 UIDs/GIDs is randomly chosen between the host UID/GIDs of 524288 and 1878982656, always starting at a multiple of 65536, and, if possible, consistently hashed from the machine name. This setting implies `--private-users-ownership=auto` (see below), which possibly has the effect that the files and directories in the container's directory tree will be owned by the appropriate users of the range picked. Using this option makes user namespace behavior fully automatic. Note that the first invocation of a previously unused container image might result in picking a new UID/GID range for it, and thus in the (possibly expensive) file ownership adjustment operation. However, subsequent invocations of the container will be cheap (unless of course the picked UID/GID range is assigned to a different use by then).
4. If the parameter is `no`, user namespacing is turned off. This is the default when `systemd-nspawn` is invoked directly. (Note that the `systemd-nspawn@.service` unit enables private users.) This option is not secure and must not be used to run untrusted code.
5. If the parameter is `identity`, user namespacing is employed with an identity mapping for the first 65536 UIDs/GIDs. This is mostly equivalent to `--private-users=0:65536`. While it does not provide UID/GID isolation, since all host and container UIDs/GIDs are chosen identically it does provide process capability isolation, but may be useful if proper user namespacing with distinct UID maps is not possible. This option is not secure and must not be used to run untrusted code.
6. If the parameter is `managed`, user namespacing is employed with in *managed* mode, i.e. allocation of a UID range is delegated to [systemd-nsresourced.service(8)](../../systemd-nsresourced.service.8.md). This mode is selected by default if invoked unprivileged, but can also be requested explicitly when privileged. In this mode a 64K UID range is automatically picked.

It is recommended to assign at least 65536 UIDs/GIDs to each container, so that the usable UID/GID range in the container covers 16 bits. For best security, do not assign overlapping UID/GID ranges to multiple containers. It is hence a good idea to use the upper 16 bit of the host 32-bit UIDs/GIDs as container identifier, while the lower 16 bits encode the container UID/GID used. This is in fact the behavior enforced by the `--private-users=pick` option.

When user namespaces are used, the GID range assigned to each container is always chosen identical to the UID range.

In most cases, `--private-users=managed` (or when privileged `--private-users=pick`, too) is the recommended option as user namespacing is advised for security, and this option massively enhances container security while operating fully automatically in most cases.

Note that the picked UID/GID range is not written to `/etc/passwd` or `/etc/group`. In fact, the allocation of the range is not stored persistently, except possibly in the file ownership of the files and directories of the container, see `--private-users-ownership=`.

Note that when user namespacing is used without UID mapping (see below) file ownership on disk reflects this, and all of the container's files and directories are owned by the container's effective user and group IDs. This means that copying files from and to the container image requires correction of the numeric UID/GID values, according to the UID/GID shift applied.

Note that for fully unprivileged operation in `managed` mode, any directory image should be owned by the foreign UID range.

Added in version 220.

## `--private-users-ownership=`

Controls how to adjust the container image's UIDs and GIDs to match the UID/GID range chosen with `--private-users=`, see above. Takes one of `off` (to leave the image as is), `chown` (to recursively `chown()` the container's directory tree as needed), `map` (in order to use transparent ID mapping mounts from UID 0 to the target UID range), `foreign` (the same, but from the foreign UID range base) or `auto` for automatically using `map` or `foreign`, where available and applicable and `chown` where not.

If `chown` is selected, all files and directories in the container's directory tree will be adjusted so that they are owned by the appropriate UIDs/GIDs selected for the container (see above). This operation is potentially expensive, as it involves iterating through the full directory tree of the container. Besides actual file ownership, file ACLs are adjusted as well.

Typically `foreign` or `map` is the best choice, since it transparently maps UIDs/GIDs in memory as needed without modifying the image, and without requiring an expensive recursive adjustment operation. However, it is not available for all file systems, currently.

The `--private-users-ownership=auto` option is implied if `--private-users=pick` or `--private-users=managed` is used. This option has no effect if user namespacing is not used.

[systemd-dissect(1)](../../systemd-dissect.1.md)'s `--shift` switch may be used to shift UID/GID ownership from or to the 0, foreign or specific container UID/GID base outside of any `systemd-nspawn` invocation.

Added in version 230.

## `--private-users-delegate=`

Takes a non-negative integer. Requests that the specified number of additional 64K UID/GID ranges are delegated into the container's user namespace. These delegated ranges are mapped 1:1 (i.e. the same UID/GID values are used inside and outside the user namespace) and can be used by nested containers to allocate their own transient UID/GID ranges via [systemd-nsresourced.service(8)](../../systemd-nsresourced.service.8.md).

This option requires `--private-users=managed`, as the delegation is performed by [systemd-nsresourced.service(8)](../../systemd-nsresourced.service.8.md) as part of the user namespace allocation. The maximum number of delegated ranges is 16. Defaults to 0, i.e. no delegation.

When this option is used with a non-zero value, the [systemd-nsresourced.service(8)](../../systemd-nsresourced.service.8.md) Varlink socket (`/run/systemd/io.systemd.NamespaceResource`) is automatically bind-mounted into the container along with the necessary discovery symlinks in `/run/systemd/userdb/` and `/run/varlink/registry/`. This allows processes inside the container to contact `systemd-nsresourced` on the host in order to allocate nested user namespaces from the delegated ranges.

Added in version 260.

## `-U`

If the kernel supports the user namespaces feature, equivalent to `--private-users=pick --private-users-ownership=auto`, otherwise equivalent to `--private-users=no`.

Note that `-U` is the default if the `systemd-nspawn@.service` template unit file is used.

Note: it is possible to undo the effect of `--private-users-ownership=chown` (or `-U`) on the file system by redoing the operation with the first UID of 0:

```
systemd-nspawn … --private-users=0 --private-users-ownership=chown
```

Added in version 230.
