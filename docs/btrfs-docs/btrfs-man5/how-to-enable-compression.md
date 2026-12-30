---
title: "btrfs(5): How to enable compression"
source: "btrfs-docs"
url: "https://btrfs.readthedocs.io/en/latest/btrfs-man5.html#how-to-enable-compression"
license: "GPL-2.0-only"
part_of: "btrfs-man5.md"
---

# btrfs(5): How to enable compression

Typically the compression can be enabled on the whole filesystem, specified for the mount point. Note that the compression mount options are shared among all mounts of the same filesystem, either bind mounts or subvolume mounts. Please refer to btrfs(5) section [MOUNT OPTIONS](mount-options.md).

```shell
$ mount -o compress=zstd /dev/sdx /mnt
```

This will enable the `zstd` algorithm on the default level (which is 3). The level can be specified manually too like `zstd:3`. Higher levels compress better at the cost of time. This in turn may cause increased write latency, low levels are suitable for real-time compression and on reasonably fast CPU don't cause noticeable performance drops.

```shell
$ btrfs filesystem defrag -czstd file
```

The command above will start defragmentation of the whole *file* and apply the compression, regardless of the mount option. The compression level can be also specified with the `--level` or `-L` argument as of version `6.14`. The compression algorithm is not persistent and applies only to the defragmentation command, for any other writes other compression settings apply.

Persistent settings on a per-file basis can be set in two ways:

```shell
$ chattr +c file
$ btrfs property set file compression zstd
```

The first command is using legacy interface of file attributes inherited from ext2 filesystem and is not flexible, so by default the *zlib* compression is set. The other command sets a property on the file with the given algorithm. (Note: setting level that way is not yet implemented.)
