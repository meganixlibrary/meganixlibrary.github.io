---
title: "homectl(1): Storage User Record Properties"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/homectl.html#Storage%20User%20Record%20Properties"
license: "LGPL-2.1-or-later"
summary: "Create, remove, change or inspect home directories"
part_of: "homectl.1.md"
---

# homectl(1): Storage User Record Properties

## `--tmp-limit=BYTES`, `--tmp-limit=PERCENT`, `--dev-shm-limit=BYTES`, `--dev-shm-limit=PERCENT`

Controls the per-user quota on `/tmp/` and `/dev/shm/` that is applied when the user logs in. Takes either an absolute value in bytes (with the usual K, M, G, T suffixes to the base of 1024), or a percentage. In the latter case the limit is applied relative to the size of the respective file system. This limit is only applied if the relevant file system is `tmpfs` and has no effect otherwise. Note that if these options are not used, a default quota might still be enforced (typically 80%.)

Added in version 258.

## `--storage=STORAGE`

Selects the storage mechanism to use for this home directory. Takes one of `luks`, `fscrypt`, `directory`, `subvolume`, `cifs`. For details about these mechanisms, see above. If a new home directory is created and the storage type is not specifically specified, [homed.conf(5)](../homed.conf.5.md) defines which default storage to use.

Added in version 245.

## `--image-path=PATH`

Takes a file system path. Configures where to place the user's home directory. When LUKS2 storage is used refers to the path to the loopback file, otherwise to the path to the home directory (which may be in `/home/` or any other accessible filesystem). When unspecified defaults to `/home/$USER.home` when LUKS storage is used and `/home/$USER.homedir` for the other storage mechanisms. Not defined for the `cifs` storage mechanism. To use LUKS2 storage on a regular block device (for example a USB stick) pass the path to the block device here. Specifying the path to a directory here when using LUKS2 storage is not allowed. Similar, specifying the path to a regular file or device node is not allowed if any of the other storage backends are used.

Added in version 245.

## `--drop-caches=BOOL`

Automatically flush OS file system caches on logout. This is useful in combination with the fscrypt storage backend to ensure the OS does not keep decrypted versions of the files and directories in memory (and accessible) after logout. This option is also supported on other backends, but should not bring any benefit there. Defaults to off, except if the selected storage backend is fscrypt, where it defaults to on. Note that flushing OS caches will negatively influence performance of the OS shortly after logout.

Added in version 250.
