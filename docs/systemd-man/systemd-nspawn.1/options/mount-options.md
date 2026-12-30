---
title: "systemd-nspawn(1): Options: Mount Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-nspawn.html#Mount%20Options"
license: "LGPL-2.1-or-later"
summary: "Spawn a command or OS in a lightweight container"
part_of: "systemd-nspawn.1/options.md"
---

# systemd-nspawn(1): Options: Mount Options

## `--bind=`, `--bind-ro=`

Bind mount a file or directory from the host into the container. Takes one of: a path argument — in which case the specified path will be mounted from the host to the same path in the container, or a colon-separated pair of paths — in which case the first specified path is the source in the host, and the second path is the destination in the container, or a colon-separated triple of source path, destination path and mount options. The source path may optionally be prefixed with a `+` character. If so, the source path is taken relative to the image's root directory. This permits setting up bind mounts within the container image. The source path may be specified as empty string, in which case a temporary directory below the host's `/var/tmp/` directory is used. It is automatically removed when the container is shut down. If the source path is not absolute, it is resolved relative to the current working directory. The `--bind-ro=` option creates read-only bind mounts. Backslash escapes are interpreted, so `\:` may be used to embed colons in either path. This option may be specified multiple times for creating multiple independent bind mount points.

Mount options are comma-separated. `rbind` and `norbind` control whether to create a recursive or a regular bind mount. Defaults to `rbind`. `noidmap`, `idmap`, `rootidmap` and `owneridmap` control ID mapping.

Using `idmap`, `rootidmap` or `owneridmap` requires support by the source filesystem for user/group ID mapped mounts. Defaults to `noidmap`. With `x` being the container's UID range offset, `y` being the length of the container's UID range, and `p` being the owner UID of the bind mount source inode on the host:

- If `noidmap` is used, any user `z` in the range `0 … y` seen from inside of the container is mapped to `x + z` in the `x … x + y` range on the host. Other host users are mapped to `nobody` inside the container.
- If `idmap` is used, any user `z` in the UID range `0 … y` as seen from inside the container is mapped to the same `z` in the same `0 … y` range on the host. Other host users are mapped to `nobody` inside the container.
- If `rootidmap` is used, the user `0` seen from inside of the container is mapped to `p` on the host. Other host users are mapped to `nobody` inside the container.
- If `owneridmap` is used, the owner of the target directory inside of the container is mapped to `p` on the host. Other host users are mapped to `nobody` inside the container.

Whichever ID mapping option is used, the same mapping will be used for users and groups IDs. If `rootidmap` or `owneridmap` are used, the group owning the bind mounted directory will have no effect.

Note that when this option is used in combination with `--private-users`, the resulting mount points will be owned by the `nobody` user. That's because the mount and its files and directories continue to be owned by the relevant host users and groups, which do not exist in the container, and thus show up under the wildcard UID 65534 (nobody). If such bind mounts are created, it is recommended to make them read-only, using `--bind-ro=`. Alternatively you can use the "idmap" mount option to map the filesystem IDs.

Added in version 198.

## `--bind-user=`

Binds the home directory of the specified user on the host into the container. Takes the name of an existing user on the host as argument. May be used multiple times to bind multiple users into the container. This does two things:

1. The user's home directory is bind mounted from the host into `/run/host/home/`, using an idmapped mount to map the host user's UID/GID to its assigned UID/GID in the container.
2. A JSON user and group record is generated in `/run/userdb/` that describes the mapped user. It contains a minimized representation of the host's user record, adjusted to the UID/GID and home directory path assigned to the user in the container. The [nss-systemd(8)](../../nss-systemd.8.md) glibc NSS module will pick up these records from there and make them available in the container's user/group databases.

The combination of the two operations above ensures that it is possible to log into the container using the same account information as on the host. The user is only mapped transiently, while the container is running, and the mapping itself does not result in persistent changes to the container (except maybe for log messages generated at login time, and similar). Note that in particular the UID/GID assignment in the container is not made persistently. If the user is mapped transiently, it is best to not allow the user to make persistent changes to the container. If the user leaves files or directories owned by the user, and those UIDs/GIDs are reused during later container invocations (possibly with a different `--bind-user=` mapping), those files and directories will be accessible to the "new" user.

The user/group record mapping only works if the container contains systemd 249 or newer, with `nss-systemd` properly configured in `nsswitch.conf`. See [nss-systemd(8)](../../nss-systemd.8.md) for details.

Note that the user record propagated from the host into the container will contain the UNIX password hash of the user, so that seamless logins in the container are possible. If the container is less trusted than the host it is hence important to use a strong UNIX password hash function (e.g. yescrypt or similar, with the `$y$` hash prefix).

When binding a user from the host into the container checks are executed to ensure that the username is not yet known in the container. Moreover, it is checked that the UID/GID allocated for it is not currently defined in the user/group databases of the container. Both checks directly access the container's `/etc/passwd` and `/etc/group`, and thus might not detect existing accounts in other databases.

Added in version 249.

## `--bind-user-shell=`

When used with `--bind-user=`, includes the specified shell in the user records of users bound into the container. Takes either a boolean or an absolute path.

- If false (the default), no shell is passed in the user records for users bound into the container. This causes bound users to the use the container's default shell.
- If true, the shells specified by the host user records are included in the user records of all users bound into the container.
- If passed an absolute path, sets that path as the shell for user records of all users bound into the container.

Note: This will not check whether the specified shells exist in the container.

This operation is only supported in combination with `--bind-user=`.

Added in version 258.

## `--bind-user-group=NAME`

When used with `--bind-user=`, includes the specified group as an auxiliary group in the user records of users bound into the container. Takes a group name.

Note: This will not check whether the specified groups exist in the container.

This operation is only supported in combination with `--bind-user=`.

Added in version 259.

## `--inaccessible=`

Make the specified path inaccessible in the container. This over-mounts the specified path (which must exist in the container) with a file node of the same type that is empty and has the most restrictive access mode supported. This is an effective way to mask files, directories and other file system objects from the container payload. This option may be used more than once in case all specified paths are masked.

Added in version 242.

## `--tmpfs=`

Mount a tmpfs file system into the container. Takes a single absolute path argument that specifies where to mount the tmpfs instance to (in which case the directory access mode will be chosen as 0755, owned by root/root), or optionally a colon-separated pair of path and mount option string that is used for mounting (in which case the kernel default for access mode and owner will be chosen, unless otherwise specified). Backslash escapes are interpreted in the path, so `\:` may be used to embed colons in the path.

Note that this option cannot be used to replace the root file system of the container with a temporary file system. However, the `--volatile=` option described below provides similar functionality, with a focus on implementing stateless operating system images.

Added in version 214.

## `--overlay=`, `--overlay-ro=`

Combine multiple directory trees into one overlay file system and mount it into the container. Takes a list of colon-separated paths to the directory trees to combine and the destination mount point.

Backslash escapes are interpreted in the paths, so `\:` may be used to embed colons in the paths.

If three or more paths are specified, then the last specified path is the destination mount point in the container, all paths specified before refer to directory trees on the host and are combined in the specified order into one overlay file system. The left-most path is hence the lowest directory tree, the second-to-last path the highest directory tree in the stacking order. If `--overlay-ro=` is used instead of `--overlay=`, a read-only overlay file system is created. If a writable overlay file system is created, all changes made to it are written to the highest directory tree in the stacking order, i.e. the second-to-last specified.

If only two paths are specified, then the second specified path is used both as the top-level directory tree in the stacking order as seen from the host, as well as the mount point for the overlay file system in the container. At least two paths have to be specified.

The source paths may optionally be prefixed with `+` character. If so they are taken relative to the image's root directory. The uppermost source path may also be specified as an empty string, in which case a temporary directory below the host's `/var/tmp/` is used. The directory is removed automatically when the container is shut down. This behaviour is useful in order to make read-only container directories writable while the container is running. For example, use `--overlay=+/var::/var` in order to automatically overlay a writable temporary directory on a read-only `/var/` directory. If a source path is not absolute, it is resolved relative to the current working directory.

For details about overlay file systems, see [Overlay Filesystem](https://docs.kernel.org/filesystems/overlayfs.html). Note that the semantics of overlay file systems are substantially different from normal file systems, in particular regarding reported device and inode information. Device and inode information may change for a file while it is being written to, and processes might see out-of-date versions of files at times. Note that this switch automatically derives the `workdir=` mount option for the overlay file system from the top-level directory tree, making it a sibling of it. It is hence essential that the top-level directory tree is not a mount point itself (since the working directory must be on the same file system as the top-most directory tree). Also note that the `lowerdir=` mount option receives the paths to stack in the opposite order of this switch.

Note that this option cannot be used to replace the root file system of the container with an overlay file system. However, the `--volatile=` option described above provides similar functionality, with a focus on implementing stateless operating system images.

Added in version 220.
