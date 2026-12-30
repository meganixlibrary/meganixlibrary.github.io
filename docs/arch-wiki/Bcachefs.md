---
title: "Bcachefs"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Bcachefs"
license: "GFDL-1.3-or-later"
categories: ["File systems"]
revision: 887566
updated: "2026-10-12"
---

# Bcachefs

**Related articles**

- [File systems](File_systems.md)

[Bcachefs](https://bcachefs.org/) is a copy on write (CoW) file system with support for multiple devices, RAID, compression, checksumming and encryption. It aims to provide modern features similar to those of [Btrfs](Btrfs.md) and [ZFS](ZFS.md).

It is built upon [Bcache](Bcache.md) and is mainly developed by Kent Overstreet.

> **Note:** Starting from 2026-04-15, the official [FAQ](https://bcachefs.org/FAQ/) states Bcachefs is stable, which was confirmed on the [1.38.6 release notes](https://www.patreon.com/bcachefs/posts/1-38-6-release-161366372). It was "considered beta quality" before: there is no downsides on keeping [backups](System_maintenance.md#backup) of all data you cannot afford to lose.

## Installation

> **Note:** The in-tree kernel module was removed in Linux 6.18.

[Install](Help/Reading.md#installation-of-packages) [bcachefs-tools](https://archlinux.org/packages/?name=bcachefs-tools) for the userspace utilities and [bcachefs-dkms](https://archlinux.org/packages/?name=bcachefs-dkms) for the kernel module.

To compile the bcachefs module, it will also be necessary to install the appropriate headers package(s) for your installed kernel(s) (e.g. [linux-headers](https://archlinux.org/packages/?name=linux-headers) for [linux](https://archlinux.org/packages/?name=linux)). When either [bcachefs-dkms](https://archlinux.org/packages/?name=bcachefs-dkms) or the kernel is updated, the kernel module will be automatically recompiled thanks to the [DKMS](Dynamic_Kernel_Module_Support.md) [pacman hook](https://wiki.archlinux.org/title/Pacman#Hooks).

## Setup

### Single drive

```
# bcachefs format /dev/sdX
# mount -t bcachefs /dev/sdX /mnt
```

### Multiple drives

Bcachefs stripes data by default, similar to RAID0. Redundancy is handled via the **replicas** option. 2 drives with `--replicas=2` is equivalent to RAID1, 4 drives with `--replicas=2` is equivalent to RAID10, etc.

```
# bcachefs format /dev/sdX /dev/sdY --replicas=n
# mount -t bcachefs /dev/sdX:/dev/sdY /mnt
```

Heterogeneous drives are supported. If they are different sizes, larger stripes will be used on some, so that they all fill up at the same rate. If they are different speeds, reads for replicated data will be sent to the ones with the lowest IO latency. If some are more reliable than others (a hardware raid device, for example) you can set `--durability=2 device` to count each copy of data on that device as 2 replicas.

### Encrypted root filesystem

Bcachefs uses a [self-rolled](https://bcachefs.org/Encryption/#Algorithms) whole filesystem encryption using ChaCha20Poly1305. To format an encrypted filesystem:

```
# bcachefs format --encrypted /dev/sdX
```

In the case of a root file system, add `bcachefs` to the [MODULES](Mkinitcpio.md#modules) and [HOOKS](Mkinitcpio.md#hooks) arrays in `/etc/mkinitcpio.conf` to prompt for file system unlock at boot or when resuming from hibernation.

> **Note:** `bcachefs` hook is currently only supported by Busybox based initial ramdisk.

### SSD caching

Bcachefs has four storage targets: metadata, background, foreground, and promote. Writes to the filesystem prioritize the foreground drives, which are then moved to the background over time. Reads are cached on the promote drives. The metadata target is usually leveraged with ultra-low read-latency NVME drives like [Intel Optane](https://www.phoronix.com/review/bcachefs-linux-2019).

> **Note:** These are only priority guidelines for a single large pool. Writes will go directly to the background if the foreground is full, or to promote if they both are. Metadata will prefer the foreground, but can be written to any of them. Be careful when removing a cache drive, as it may still contain data. See [#Removing a device](Bcachefs.md#removing-a-device).

A recommended configuration is to use an ssd group for the foreground and promote, and an hdd group for the background (a writeback cache).

```
# bcachefs format \
    --label=ssd.ssd1 /dev/sdA \
    --label=ssd.ssd2 /dev/sdB \
    --label=hdd.hdd1 /dev/sdC \
    --label=hdd.hdd2 /dev/sdD \
    --label=hdd.hdd3 /dev/sdE \
    --label=hdd.hdd4 /dev/sdF \
    --replicas=2 \
    --foreground_target=ssd \
    --promote_target=ssd \
    --background_target=hdd
# mount -t bcachefs /dev/sdA:/dev/sdB:/dev/sdC:/dev/sdD:/dev/sdE:/dev/sdF /mnt
```

For a writethrough cache, do the same as above, but set `--durability=0 device` on each of the ssd devices. For a writearound cache, foreground target to the hdd group, and promote target to the ssd group.

### Mounting

The default way of mounting is to specify every device in the mount directive.

```
# mount -t bcachefs /dev/sdA:/dev/sdB:/dev/sdC:/dev/sdD:/
```

The `mount.bcachefs` command supports mounting a filesystem by UUID, which is displayed by `bcachefs format` on filesystem creation.

```
# mount.bcachefs UUID=f66d108f-83d2-4679-b50b-7d5e710f6a2b /mnt/
```

To mount a single or multi-device on boot, add `bcachefs` to both the `MODULES` and `HOOKS` arrays in `/etc/mkinitcpio.conf` and [regenerate the initramfs](Mkinitcpio.md#image-creation-and-activation).

## Configuration

The filesystem options can be found in the [bcachefs documentation.](https://bcachefs-docs.readthedocs.io/en/latest/options.html)

Most options can be set

- during `bcachefs format`,
- after format with `bcachefs set-fs-option`,
- at mount time with `mount -o option=value`,
- or through sysfs, for example, `echo X > /sys/fs/bcachefs/UUID/options/option`.

Mount options override those set by the other methods, which save them to the filesystem's superblock.

> **Note:** The filesystem must be mounted for sysfs to be available. All operations except fsck are possible on a live filesystem.

Examples of some options are:

**Bcachefs options**

| Option | Defaults | Description |
|---|---|---|
| metadata_checksum | `crc32c` | The checksum algorithm to be used for metadata writes. You can choose one of `none`, `crc32c`, `crc64`, `xxhash`. |
| data_checksum | `crc32c` | The checksum algorithm to be used for data writes, shares the same options as `metadata_checksum`. |
| compression | `none` | The algorithm to be used for (foreground) compression. You can choose one of `none`, `lz4`, `gzip`, `zstd`. |
| background_compression | `none` | The algorithm to be used for (background) compression, shares the sameoptions as `compression`. Enabling it allows to change the compression used. |
| str_hash | `siphash` | The hashing function to be used for directory entries and xattrs. You can choose one of `crc32c`, `crc64` and `siphash`. |
| nocow | \- | All writes will be done in place when possible. Snapshots and reflinks will still cause writes to be COW, this option implicitly disables data checksumming, compression and encryption. |
| encrypted | \- | Enables [encryption](https://bcachefs.org/Encryption/) on the filesystem (chacha20/poly1305); passphrase will be prompted for. |

The following can also be set on a per directory or per file basis with `bcachefs setattr file --option=value`. It will propagate options recursively if you set it on a directory.

> **Note:** The rebalance thread does not yet adjust replicas in the background. That means that if you change replica options on files you have to manually run the rereplicate command to ensure old files follow the new rule.

- data_replicas
- data_checksum
- compression, background_compression
- foreground_target, background_target, promote_target

To check what options are active you can do `getfattr -d -m 'bcachefs_effective\.' directory/file`

> **Note:** Disk usage reporting currently shows uncompressed size. Compression is otherwise complete.

### Changing a device's group

The group of a device can be changed through the sysfs.

```
# echo group.drive_name > /sys/fs/bcachefs/filesystem_uuid/dev-X/label
```

> **Note:** This requires a remount to take effect.

### Adding a device

```
# bcachefs device add --label=group.drive_name /mnt /dev/device
```

If this is the first drive in a group, you will need to change the target settings to make use of it. This example is for adding a cache drive.

```
# echo new_group > /sys/fs/bcachefs/filesystem_uuid/options/promote_target
# echo new_group > /sys/fs/bcachefs/filesystem_uuid/options/foreground_target
# echo old_group > /sys/fs/bcachefs/filesystem_uuid/options/background_target
```

> **Note:** Only new writes will be striped across added devices. Existing ones will be unchanged until disk usage reaches a certain threshold, when the disk rebalance is triggered. It is not currently possible to manually trigger a rebalance/restripe.

### Removing a device

First make sure there are at least 2 metadata replicas (Evacuate does not appear to work for metadata). If your data and metadata are already replicated, you may skip this step.

```
# echo 2 > /sys/fs/bcachefs/UUID/options/metadata_replicas
# bcachefs data rereplicate /mnt
# bcachefs device set-state ro device
# bcachefs device evacuate device
```

Setting state *ro* meaning *read-only*.

To remove the device:

```
# bcachefs device remove device
# bcachefs data rereplicate /mnt
```

### Replication

Metadata and data replication levels in Bcachefs can be configured independently to control redundancy and durability. The following options define both the synchronous (immediate) replication, which is performed atomically at write time to ensure data integrity, and the eventual replication target, which is fulfilled asynchronously in the background to improve redundancy and fault tolerance:

- `--replicas=X` sets both the **target** number of metadata and data replicas.
- `--metadata_replicas=X` sets the **target** number of metadata replicas to be maintained in the background during normal operation and rebalancing.
- `--data_replicas=X` sets the **target** number of data replicas to be maintained *eventually*.
- `--metadata_replicas_required=X` sets the **minimum** number of metadata replicas that must be written **synchronously** before the metadata is considered committed.
- `--data_replicas_required=X` sets the **minimum** number of data replicas that must be written **synchronously** before the data is considered committed.

> **Note:** The distinction between `--[meta]data_replicas_required` and `--[meta]data_replicas` is important, as the `_replicas_required` value sets the floor for the number of replicas that will be written immediately, whereas the `_replicas` value sets the target number of replicas that will eventually be written to. Think of `_replicas_required` as *can run in degraded mode if we're only able to do this many writes* [\[1\]](https://github.com/koverstreet/bcachefs-tools/issues/225#issuecomment-2050593447).

### Compression

Compression is set with the `--compression=` option. It is also possible to set the compression level. As an example to set zstd compression level 5, you can use `--compression=zstd:5`.

> **Note:** Currently multithreaded compression is not implemented yet. [\[2\]](https://github.com/koverstreet/bcachefs/issues/771)

### Subvolumes

Bcachefs supports subvolumes and snapshots with a similar userspace interface as [Btrfs](Btrfs/configuring-the-file-system.md#subvolumes). A new subvolume may be created empty, or it may be created as a snapshot of another subvolume. Snapshots are writeable and may be snapshot-ted again, creating a tree of snapshots.

Snapshots are very cheap to create: they’re not based on cloning of COW btrees as with [Btrfs](Btrfs/configuring-the-file-system.md#subvolumes), but instead are based on versioning of individual keys in the btrees. Many thousands or millions of snapshots can be created, with the only limitation being disk space.

#### Creating a subvolume

To create a new, empty subvolume:

```
# bcachefs subvolume create /path/to/subvolume
```

#### Deleting a subvolume

To delete an existing subvolume or snapshot:

```
# bcachefs subvolume delete /path/to/subvolume
```

#### Creating a snapshot of an existing subvolume

To create a snapshot of an existing subvolume:

```
# bcachefs subvolume snapshot /path/to/source /path/to/dest
```

A subvolume can also be deleting with a normal rmdir after deleting all the contents, as with `rm -rf`.

Features including recursive snapshot creation and a method for recursively listing subvolume are still to be implemented.

## Tips and tricks

> **This article or section needs expansion.** **Reason:** Information on auto-mounting would be useful (Discuss in [Talk:Bcachefs](https://wiki.archlinux.org/title/Talk:Bcachefs))

Check the [journal](Systemd/Journal.md) for more useful error messages.

### Flag Ordering

Some `bcachefs format` flags are set based upon their argument order and only affect drives that come after the flag is toggled. For example, if you want SSDs to have `--durability=0` and enable `--discard` while HDDs use defaults, make sure arguments are passed in the following order:

```
# bcachefs format \
    --label=hdd.hdd1 /dev/sdC \
    --label=hdd.hdd2 /dev/sdD \
    --label=hdd.hdd3 /dev/sdE \
    --label=hdd.hdd4 /dev/sdF \
    --durability=0 --discard \
    --label=ssd.ssd1 /dev/sdA \
    --label=ssd.ssd2 /dev/sdB \
    --replicas=2 \
    --foreground_target=ssd \
    --promote_target=ssd \
    --background_target=hdd
```

### Setting replicas after format

It is possible to set replica count after format using `set-fs-option`.

```
# bcachefs set-fs-option --metadata_replicas=2 --data_replicas=2 /dev/sdX
```

Afterwards you'll need to tell bcachefs to ensure that all files have a replica with:

```
# bcachefs data rereplicate /mnt
```

## Troubleshooting

### 32-bit programs cannot see directory contents

Some 32-bit programs may fail to retrieve contents of directories in Bcachefs, due to incompatibility of data returned by the filesystem when a [readdir(3)](https://man.archlinux.org/man/readdir.3) syscall is performed. [\[3\]](https://github.com/koverstreet/bcachefs/issues/650)

This can be worked around by temporarily using a different filesystem, such as [tmpfs](Tmpfs.md), for such a program to read and write from.

### swapfile contains holes or other unsupported extents.

Bcachefs does not currently support [swapfiles](https://github.com/koverstreet/bcachefs/issues/368).

### Multi-device fstab

There is currently [a bug in systemd](https://github.com/systemd/systemd/issues/8234) that does not make it possible for it to mount a multi-device bcachefs filesystem at boot using devices separated by colons in [fstab](Fstab.md). It will work when doing `mount -a`, but will not mount at boot. However since [bcachefs-tools](https://archlinux.org/packages/?name=bcachefs-tools) version 1.7.0 it is possible to mount a multi-device array using one device node; this allows the use of the normal [UUID](Persistent_block_device_naming.md#by-uuid) specifier.

```
# UUID=10176fc9-c4fa-4a30-9fd0-a756d861c4cd     /mnt   bcachefs defaults,nofail 0 0
```

The filesystem UUID / External UUID can be found by either using:

```
# bcachefs fs usage /mnt
# bcachefs show-super /dev/sdXY
```

### Mounting an encrypted device errors

When the mounting of a device created with the `--encrypted` option fails after `bcachefs unlock /dev/sdXY` with

```
ERROR - bcachefs::commands::cmd_mount: Fatal error: Required key not available
```

It can be worked-around by manually linking the keys to the session[\[4\]](https://lore.kernel.org/all/6018852.lOV4Wx5bFT@lichtvoll.de/):

```
# keyctl link @u @s
# mount /dev/sdXY /mnt
Enter passphrase:
```

The renewed entry of the passphrase queried by *mount* is not necessary (pressing `Enter` suffices).

## See also

- [Official Manual](https://bcachefs.org/bcachefs-principles-of-operation.pdf)
- [Kent Overstreet's Patreon page](https://www.patreon.com/bcachefs)
- [Wikipedia:Bcachefs](https://en.wikipedia.org/wiki/Bcachefs)
- [bcachefs on ReadTheDocs](https://bcachefs-docs.readthedocs.io/en/latest/introduction.html)
