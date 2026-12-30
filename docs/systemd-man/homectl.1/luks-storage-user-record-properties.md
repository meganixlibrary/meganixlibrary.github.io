---
title: "homectl(1): LUKS Storage User Record Properties"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/homectl.html#LUKS%20Storage%20User%20Record%20Properties"
license: "LGPL-2.1-or-later"
summary: "Create, remove, change or inspect home directories"
part_of: "homectl.1.md"
---

# homectl(1): LUKS Storage User Record Properties

## `--fs-type=TYPE`

When LUKS2 storage is used configures the file system type to use inside the home directory LUKS2 container. One of `btrfs`, `ext4`, `xfs`. If not specified [homed.conf(5)](../homed.conf.5.md) defines which default file system type to use. Note that `xfs` is not recommended as its support for file system resizing is too limited.

Added in version 245.

## `--luks-discard=BOOL`

When LUKS2 storage is used configures whether to enable the `discard` feature of the file system. If enabled the file system on top of the LUKS2 volume will report empty block information to LUKS2 and the loopback file below, ensuring that empty space in the home directory is returned to the backing file system below the LUKS2 volume, resulting in a "sparse" loopback file. This option mostly defaults to off, since this permits over-committing home directories which results in I/O errors if the underlying file system runs full while the upper file system wants to allocate a block. Such I/O errors are generally not handled well by file systems nor applications. When LUKS2 storage is used on top of regular block devices (instead of on top a loopback file) the discard logic defaults to on.

Added in version 245.

## `--luks-offline-discard=BOOL`

Similar to `--luks-discard=`, controls the trimming of the file system. However, while `--luks-discard=` controls what happens when the home directory is active, `--luks-offline-discard=` controls what happens when it becomes inactive, i.e. whether to trim/allocate the storage when deactivating the home directory. This option defaults to on, to ensure disk space is minimized while a user is not logged in.

Added in version 246.

## `--luks-extra-mount-options=OPTIONS`

Takes a string containing additional mount options to use when mounting the LUKS volume. If specified, this string will be appended to the default, built-in mount options. Defaults to "compress=zstd:1,noacl,user_subvol_rm_allowed".

Added in version 250.

## `--luks-cipher=CIPHER`, `--luks-cipher-mode=MODE`, `--luks-volume-key-size=BYTES`, `--luks-pbkdf-type=TYPE`, `--luks-pbkdf-hash-algorithm=ALGORITHM`, `--luks-pbkdf-force-iterations=ITERATIONS`, `--luks-pbkdf-time-cost=SECONDS`, `--luks-pbkdf-memory-cost=BYTES`, `--luks-pbkdf-parallel-threads=THREADS`, `--luks-sector-size=BYTES`

Configures various cryptographic parameters for the LUKS2 storage mechanism. See [cryptsetup(8)](https://man7.org/linux/man-pages/man8/cryptsetup.8.html) for details on the specific attributes.

Note that `homectl` uses bytes for key size, like `/proc/crypto`, but [cryptsetup(8)](https://man7.org/linux/man-pages/man8/cryptsetup.8.html) uses bits.

Added in version 245.

## `--auto-resize-mode=`

Configures whether to automatically grow and/or shrink the backing file system on login and logout. Takes one of the strings `off`, `grow`, `shrink-and-grow`. Only applies to the LUKS2 backend currently, and if the btrfs file system is used inside it (since only then online growing/shrinking of the file system is supported). Defaults to `shrink-and-grow`, if LUKS2/btrfs is used, otherwise is off. If set to `off` no automatic shrinking/growing during login or logout is done. If set to `grow` the home area is grown to the size configured via `--disk-size=` should it currently be smaller. If it already matches the configured size or is larger no operation is executed. If set to `shrink-and-grow` the home area is also resized during logout to the minimal size the used disk space and file system constraints permit. This mode thus ensures that while a home area is activated it is sized to the configured size, but while deactivated it is compacted taking up only the minimal space possible. Note that if the system is powered off abnormally or if the user otherwise not logged out cleanly the shrinking operation will not take place, and the user has to re-login/logout again before it is executed again.

Added in version 250.

## `--rebalance-weight=`

Configures the weight parameter for the free disk space rebalancing logic. Only applies to the LUKS2 backend (since for the LUKS2 backend disk space is allocated from a per-user loopback file system instead of immediately from a common pool like the other backends do it). In regular intervals free disk space in the active home areas and their backing storage is redistributed among them, taking the weight value configured here into account. Expects an integer in the range 1…10000, or the special string `off`. If not specified, defaults to 100. The weight is used to scale free space made available to the home areas: a home area with a weight of 200 will get twice the free space as one with a weight of 100; a home area with a weight of 50 will get half of that. The backing file system will be assigned space for a weight of 20. If set to `off` no automatic free space distribution is done for this home area. Note that resizing the home area explicitly (with `homectl resize` see below) will implicitly turn off the automatic rebalancing. To reenable the automatic rebalancing use `--rebalance-weight=` with an empty parameter.

Added in version 250.
