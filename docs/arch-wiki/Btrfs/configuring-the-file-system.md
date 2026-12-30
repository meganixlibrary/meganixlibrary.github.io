---
title: "Btrfs: Configuring the file system"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Btrfs#Configuring_the_file_system"
license: "GFDL-1.3-or-later"
categories: ["File systems"]
revision: 887521
updated: "2026-10-11"
part_of: "Btrfs.md"
---

# Btrfs: Configuring the file system

## Copy-on-Write (CoW)

By default, Btrfs uses [copy-on-write](https://en.wikipedia.org/wiki/copy-on-write) for all files all the time. Writes do not overwrite data in place; instead, a modified copy of the block is written to a new location, and metadata is updated to point at the new location. See the [Btrfs Sysadmin Guide section](https://archive.kernel.org/oldwiki/btrfs.wiki.kernel.org/index.php/SysadminGuide.html#Copy_on_Write_.28CoW.29) for implementation details, as well as advantages and disadvantages.

### Disabling CoW

> **Warning:** Disabling CoW in Btrfs also disables checksums. Btrfs will not be able to detect corrupted `nodatacow` files. When combined with RAID 1, power outages or other sources of corruption can cause the data to become out of sync.

To disable copy-on-write for newly created files in a mounted subvolume, use the `nodatacow` mount option. This will only affect newly created files. Copy-on-write will still happen for existing files. The `nodatacow` option also disables compression. See [btrfs(5)](https://man.archlinux.org/man/btrfs.5) for details.

> **Note:**
> - From [btrfs(5) § MOUNT OPTIONS](https://man.archlinux.org/man/btrfs.5#MOUNT_OPTIONS): "within a single file system, it is not possible to mount some subvolumes with `nodatacow` and others with `datacow`. The mount option of the first mounted subvolume applies to any other subvolumes."
> - Even with Copy-on-Write disabled, it may still be triggered in certain cases. See [#Cases where CoW is still triggered](configuring-the-file-system.md#cases-where-cow-is-still-triggered) below for details.

To disable copy-on-write for single files/directories, do:

```
$ chattr +C /dir/file
```

> **Note:** From [Btrfs documentation: File attributes](https://btrfs.readthedocs.io/en/latest/Common-features.html#attributes): "When set on a directory, all newly created files will inherit this attribute. Due to implementation limitations, this flag can be set/unset only on empty files."

> **Tip:** In accordance with the note above, you can use the following trick to disable copy-on-write on existing files in a directory:
> ```
> $ mv /path/to/dir /path/to/dir_old
> $ mkdir /path/to/dir
> $ chattr +C /path/to/dir
> $ cp -a --reflink=never /path/to/dir_old/. /path/to/dir
> $ rm -rf /path/to/dir_old
> ```
>
> Make sure that the data are not used during this process. For more on the use of the `--reflink=never` option, see [#Effect on copying](configuring-the-file-system.md#effect-on-copying) below.

#### Cases where CoW is still triggered

Copy-on-Write will *still* be triggered if a file with the NOCOW attribute (+C) has more than one reference (for example, a copy created via `cp` using [reflink](https://btrfs.readthedocs.io/en/latest/Reflink.html#reflink) or a snapshot made by Btrfs).

##### Effect on copying

When using `cp` to copy files, the NOCOW attribute is *not* determined by the source file, but by the destination path—either inherited from the directory or determined by whether the subvolume is mounted with the `nodatacow` option. Reflink copying is possible only if both the source and destination files either have or do not have the NOCOW attribute. The actual behavior depends on the `--reflink` option, with three possible outcomes:

- With `--reflink=auto` (default): If the NOCOW attributes match, reflink is used; otherwise, a deep copy is made.
- With `--reflink` (or `--reflink=always`): If the NOCOW attributes match, reflink is used; if they differ, the operation fails.
- With `--reflink=never`: A deep copy is always performed.

For more information on the `--reflink` option, refer to [cp(1)](https://man.archlinux.org/man/cp.1).

##### Effect on snapshots

If a file has copy-on-write disabled (NOCOW) and a [snapshot](usage.md#snapshots) is taken, the first write to a file block after the snapshot [will be a COW operation](https://www.spinics.net/lists/linux-btrfs/msg33090.html) because the snapshot locks the old file blocks in place. However, the file will retain the NOCOW attribute and any subsequent writes to the same file block will be in-place until the next snapshot.

Frequent snapshots can reduce the effectiveness of NOCOW, as COW is still required on the first write. To avoid copy-on-write for such files altogether, put them in a separate subvolume and do not take snapshots of that subvolume.

## Compression

Btrfs supports [transparent and automatic compression](https://btrfs.readthedocs.io/en/latest/Compression.html). This reduces the size of files as well as significantly increases the lifespan of flash-based media by reducing write amplification. See [Fedora:Changes/BtrfsByDefault#Compression](https://fedoraproject.org/wiki/Changes/BtrfsByDefault#Compression), [\[2\]](https://lists.fedoraproject.org/archives/list/devel@lists.fedoraproject.org/message/NTV77NFF6NDZM3QTPUM2TQZ5PCM6GOO2/), and [\[3\]](https://pagure.io/fedora-btrfs/project/issue/36#comment-701551). It can also [improve performance](https://www.phoronix.com/scan.php?page=article&item=btrfs_compress_2635&num=1), in some cases (e.g. single thread with heavy file I/O), while obviously harming performance in other cases (e.g. multi-threaded and/or CPU intensive tasks with large file I/O). Better performance is generally achieved with the fastest compress algorithms, *zstd* and *lzo*, and some [benchmarks](https://www.phoronix.com/scan.php?page=article&item=btrfs-zstd-compress) provide detailed comparisons.

### Compression types

Btrfs supports the compression algorithms `zlib` ([DEFLATE](https://en.wikipedia.org/wiki/Deflate) provided by [zlib](https://en.wikipedia.org/wiki/zlib)), `lzo` ([LZO](https://en.wikipedia.org/wiki/LZO)), and `zstd` ([Zstandard](https://en.wikipedia.org/wiki/Zstandard) implemented by [zstd](https://github.com/torvalds/linux/tree/master/lib/zstd)). LZO has no compression levels, whereas zlib and zstd have adjustable compression levels (zlib: 1-9; zstd: -15 to -1, 1-15, must be integers). Higher levels provide better compression but require more processing time. Changing the levels will affect CPU and I/O throughput differently, so they should be checked / benchmarked before and after changing. For more information about compression types, see [btrfs(5) § COMPRESSION](https://man.archlinux.org/man/btrfs.5#COMPRESSION).

> **Warning:** Systems using older kernels or [btrfs-progs](https://archlinux.org/packages/?name=btrfs-progs) without `zstd` support (especially levels -15 to -1) may be unable to read or repair your file system if you use this option.

### Enabling compression

#### For filesystems

The `compress=alg[:level]` mount option enables automatically considering compression for every write to the filesystem, where `alg` is either `zlib`, `lzo`, `zstd`, or `no` (for no compression), and the optional `level` specifies the compression level (defaults to 3 when not specified or set to 0; not applicable for `lzo`). Using this option, Btrfs will check if compressing the **first data block** of a file write shrinks it. If it does, the entire write to that file will be compressed. If it does not, the file is marked as `NOCOMPRESS`, and **both the current write and all subsequent writes** to that file will not be compressed [\[4\]](https://btrfs.readthedocs.io/en/latest/Compression.html#incompressible-data). This is done to prevent making the disk wait to start writing until all of the data to be written is fully given to Btrfs and compression is attempted.

> **Note:**
> - Compression mount options are shared across all mount points of the same filesystem (including different subvolumes and bind mounts) [\[5\]](https://btrfs.readthedocs.io/en/latest/Compression.html#incompressible-data).
> - If one write to a file cannot be compressed, subsequent writes will not be compressed either.

Alternatively you can set the compression property on a btrfs subvolume and it will persist and apply regardless of how it is mounted, use the `btrfs property set / compression alg` where `alg` can be `zstd` or `zstd:n` where `n` is the level of compression.

> **This article or section needs expansion.** **Reason:** Missing reference for the "empirical testing" mentioned in the following paragraph, and the percentage descriptions in the original text are not accurate. (Discuss in [Talk:Btrfs](https://wiki.archlinux.org/title/Talk:Btrfs))

The `compress-force=alg[:level]` mount option can be used instead, which makes Btrfs check **each data block of every write** and decide whether to compress them individually. Empirical testing on multiple mixed-use systems showed that using `compress-force=zstd` can significantly improve space savings (from 10% to 20%) compared to `compress=zstd`, but this causes (slightly) higher CPU usage and longer write times without purpose. However, forcing compression is against [official Btrfs guidelines](https://btrfs.readthedocs.io/en/latest/Compression.html#incompressible-data).

Only files created or modified after adding either of the above mount options will be automatically compressed.

> **Tip:** To enable compression when installing Arch to an empty Btrfs partition, use the `compress` option when [mounting](../File_systems.md#mount-a-file-system) the file system before installation: `mount -o compress=zstd /dev/sdxY /mnt/`. During configuration, add the same `compress` mount option to the root file system in [fstab](../Fstab.md).

#### For existing files

To apply compression to existing files, use the `btrfs filesystem defragment -calg` command, where `alg` is either `zlib`, `lzo` or `zstd`. To specify the compression level, use the `-L` option, otherwise the default level is used (not applicable for `lzo`). For example, to re-compress all files with `zstd` and compression level 1, run the following command:

```
# btrfs -v filesystem defragment -r -czstd -L1 /
```

> **Warning:** Defragmenting a file which has a COW copy (either a snapshot copy or one made with `cp`) may result in two unrelated files, potentially greatly increasing disk usage.

Using the above method to compress files is not persistent; other write operations will apply the original compression settings.

The following two methods can persistently enable compression for individual files:

```
$ chattr +c file
$ btrfs property set file compression zstd
```

The first command uses the legacy interface of file attributes inherited from the ext2 filesystem and is not flexible, defaulting to `zlib` compression algorithm. The second command can specify the compression algorithm, but specifying compression levels is not yet implemented, so the default level 3 is used (not applicable for `lzo`).

### View compression types and ratios

[compsize](https://archlinux.org/packages/?name=compsize) takes a list of files or directories (or an entire Btrfs file system) and outputs the compression types used and actual compression ratios (compressed size/uncompressed size). Uncompressed size may not match the number given by other programs such as [du(1)](https://man.archlinux.org/man/du.1), because every extent is counted once and only once—even if it has multiple [reflinks](https://btrfs.readthedocs.io/en/latest/Reflink.html#reflink), or if parts of it are no longer used anywhere but have not been garbage collected.

The `-x` option keeps it on a single file system, which is useful in situations like `compsize -x /` to avoid it from attempting to access non-Btrfs subdirectories and failing the entire run.

## Subvolumes

"A Btrfs subvolume is not a block device (and cannot be treated as one) instead, a Btrfs subvolume can be thought of as a POSIX file namespace. This namespace can be accessed via the top-level subvolume of the file system, or it can be mounted in its own right." [\[6\]](https://archive.kernel.org/oldwiki/btrfs.wiki.kernel.org/index.php/SysadminGuide.html#Subvolumes)

Each Btrfs file system has a top-level subvolume with ID 5. This subvolume cannot be removed or replaced by another subvolume. The top-level subvolume has path `/` on the file system and other subvolumes are *nested* below the top-level subvolume. However, subvolumes can be moved around in the file system and their path may change, whereas their ID cannot.

By default, the top-level subvolume is mounted when mounting the file system. Options allow to [mount a specific subvolume](configuring-the-file-system.md#mounting-subvolumes) instead.

A major use case for subvolumes are [snapshots](usage.md#snapshots).

See the following links for more details:

- [Btrfs Documentation](https://btrfs.readthedocs.io/en/latest/Subvolumes.html)
- [Btrfs Wiki SysadminGuide#Subvolumes](https://archive.kernel.org/oldwiki/btrfs.wiki.kernel.org/index.php/SysadminGuide.html#Subvolumes)
- [Btrfs Wiki Trees](https://archive.kernel.org/oldwiki/btrfs.wiki.kernel.org/index.php/Trees.html)

### Creating a subvolume

To create a subvolume, the Btrfs file system must be mounted.

```
# btrfs subvolume create /path/to/subvolume
```

> **Note:**
> - You can use `--parents` to automatically create parent directories if they do not exist.
> - If the top-level subvolume is not mounted and you want to create subvolumes inside it, you can temporarily mount it by specifying `subvolid=5`. See [#Mounting subvolumes](configuring-the-file-system.md#mounting-subvolumes).

### Listing subvolumes

To see a list of all subvolumes of the filesystem that `path` belongs to:

```
# btrfs subvolume list -t path
```

`-t` triggers a more readable table view.

### Deleting a subvolume

To delete a subvolume:

```
# btrfs subvolume delete /path/to/subvolume
```

If the subvolume contains other subvolumes that should be deleted, add the `-R`/`--recursive` option. Alternatively, a subvolume can be deleted like a regular directory (`rm -r`, `rmdir`).

> **Warning:** Make sure that a subvolume is not mounted before deleting it. Deleting a mounted subvolume can lead to filesystem inconsistencies.

### Mounting subvolumes

Subvolumes can be mounted using the `subvol=/path/to/subvolume` or `subvolid=objectid` mount options. One can mimic traditional file system partitions by creating various subvolumes under the top level of the file system and then mounting them at the appropriate mount points.

For example, the following mounts the top-level subvolume to `/mnt/` and creates two subvolumes named `subvol_root` and `subvol_home`. When the top-level subvolume is unmounted, the new subvolumes are mounted to `/mnt/` and `/mnt/home/`:

```
# mount device /mnt/ -o subvolid=5
# btrfs subvolume create /mnt/subvol_root/
# btrfs subvolume create /mnt/subvol_home/
# umount /mnt/
# mount -o subvol=/subvol_root device /mnt/
# mount -o subvol=/subvol_home --mkdir device /mnt/home/
```

Referencing a subvolume with the `subvol` mount option requires using the path relative to the *top-level subvolume*. This can be different from the path where the top-level subvolume is mounted.

> **Tip:**
> - It is preferable to mount using `subvol=/path/to/subvolume`, rather than the subvolid, as the subvolid may change when restoring [#Snapshots](usage.md#snapshots), requiring a change of mount configuration.
> - Changing subvolume layouts is made simpler by not using the top-level subvolume (ID=5) as `/` (which is done by default). Instead, consider creating a subvolume to house your actual data and mounting it as `/`.

> **Note:** From [btrfs(5) § MOUNT OPTIONS](https://man.archlinux.org/man/btrfs.5#MOUNT_OPTIONS): "Most mount options apply to the **whole file system**, and only the options for the first subvolume to be mounted will take effect. This is due to lack of implementation and may change in the future."

See [Snapper#Suggested filesystem layout](../Snapper.md#suggested-filesystem-layout), [Btrfs SysadminGuide#Managing Snapshots](https://archive.kernel.org/oldwiki/btrfs.wiki.kernel.org/index.php/SysadminGuide.html#Managing_Snapshots), and [SysadminGuide#Layout](https://archive.kernel.org/oldwiki/btrfs.wiki.kernel.org/index.php/SysadminGuide.html#Layout) for example file system layouts using subvolumes.

### Mounting subvolume as root

To use a subvolume as the root mountpoint, either make it the [default subvolume](configuring-the-file-system.md#changing-the-default-sub-volume), or specify the subvolume via a [kernel parameter](../Kernel_parameters.md) using `rootflags=subvol=/path/to/subvolume`. Edit the root mountpoint in `/etc/fstab` and specify the mount option `subvol=`. Alternatively, the subvolume can be specified with its id, `rootflags=subvolid=objectid` as kernel parameter and `subvolid=objectid` as mount option in `/etc/fstab`. It is preferable to mount using `subvol=/path/to/subvolume`, rather than the subvolid, as the subvolid may change when restoring [#Snapshots](usage.md#snapshots), requiring a change of mount configuration, or else the system will not boot.

### Changing the default sub-volume

The default sub-volume is mounted if no `subvol=` mount option is provided. To change the default subvolume, do:

```
# btrfs subvolume set-default subvolume-id /
```

where *subvolume-id* can be found by [listing](configuring-the-file-system.md#listing-subvolumes).

Changing the default subvolume with `btrfs subvolume set-default` will make the top level of the file system inaccessible, except by use of the `subvol=/` or `subvolid=5` mount options [\[7\]](https://btrfs.readthedocs.io/en/latest/Administration.html).

> **Note:**
> - [GRUB](../GRUB.md)'s `grub-mkconfig` script does *not* respect Btrfs default subvolume settings. If `/` is the top-level subvolume, it will never specify `subvol=/` or `subvolid=5` mount options, which may cause boot failure. If `/` is not the top-level subvolume, it will always specify the corresponding `subvol` option, making it impossible to fall back by simply setting the default subvolume ([bug report](https://savannah.gnu.org/bugs/?func=detailitem&item_id=66509)). Currently this can be resolved by manually modifying the `rootflags` [kernel parameter](../Kernel_parameters.md) in `grub.cfg` (see [#Mounting subvolumes](configuring-the-file-system.md#mounting-subvolumes)), or by using tools to automatically create boot entries for snapshots in [GRUB](../GRUB.md) (see [#Booting into snapshots](tips-and-tricks.md#booting-into-snapshots)). Additionally, if the actual location of `grub.cfg` changes, such as when the subvolume containing `/boot` changes, you need to run `grub-install` again. See [this forum thread](https://bbs.archlinux.org/viewtopic.php?pid=1615373).
> - If you plan to use one of the [Synchronization and backup programs](../Synchronization_and_backup_programs.md), it is recommended to not change the default subvolume as it can cause problems when restoring a snapshot for any subvolume other than the default. For instance, [Timeshift](../Timeshift.md) creates a path `timeshift-btrfs` relative to the default subvolume of the filesystem to store the snapshots, and having a seperate non-default subvolume for root and home is preferred.

## Quota

The concept of [disk quota](https://en.wikipedia.org/wiki/Disk_quota) has a long tradition in the Unix world. Traditional quotas are based on file ownership, controlling space usage by limiting the total size of all files owned by users. While this approach is straightforward for file management, it has limitations in directory-level restrictions, typically requiring partitioning at installation time and lacking dynamic adjustment capabilities. Btrfs adopts a different quota design philosophy from traditional Unix systems and does not support traditional [user- or group](../Users_and_groups.md)-based quota functionality. This is because its modern storage features (such as [#Snapshots](usage.md#snapshots), [#Copy-on-Write (CoW)](configuring-the-file-system.md#copy-on-write-cow), [#Deduplication](usage.md#deduplication), and [#Compression](configuring-the-file-system.md#compression)) make traditional quota space calculations extremely complex and inaccurate [\[8\]](https://btrfs.readthedocs.io/en/latest/Qgroups.html). As an alternative, Btrfs uses a subvolume-based quota mechanism, currently providing two implementation approaches — traditional [#Quota groups (qgroups)](configuring-the-file-system.md#quota-groups-qgroups) and the newer [#Simple quotas (squotas)](configuring-the-file-system.md#simple-quotas-squotas) (introduced in kernel 6.7 released in late 2023) to achieve similar space management effects. While this increases management complexity, it provides more flexible and precise storage control capabilities, allowing directory size limitations without partitioning and enabling dynamic quota adjustments.

> **Note:** Quota management is only possible after mounting a Btrfs filesystem (or any of its subvolumes).

### Quota groups (qgroups)

> **Warning:** While [Btrfs qgroups](https://btrfs.readthedocs.io/en/latest/Qgroups.html) are considered stable for general use, enabling qgroups, especially in environments with frequent creation of large numbers of snapshots, can still lead to performance degradation, particularly during snapshot deletion. Qgroup accounting introduces additional metadata overhead and may affect system responsiveness under high-intensity snapshot workloads.
>
> Recent kernel improvements (5.15 and later versions) have fixed many [historical issues](https://archive.kernel.org/oldwiki/btrfs.wiki.kernel.org/index.php/Quota_support.html#Known_issues), but [some limitations remain](https://lwn.net/Articles/944371/), particularly in advanced application scenarios such as deeply nested subvolumes or complex qgroup hierarchical structures. The suggestion written here since 2016 — to carefully evaluate specific use cases before enabling qgroups — still applies today. Please be sure to consult the latest [Btrfs documentation](https://btrfs.readthedocs.io/en/latest/Qgroups.html) for current detailed information. It is worth noting that to address the performance issues of qgroups, Btrfs introduced the [#Simple quotas (squotas)](configuring-the-file-system.md#simple-quotas-squotas) functionality, providing an alternative solution with slightly less flexibility but better performance.

Btrfs's precise quota support is implemented through qgroups above subvolumes. Qgroups are represented using *qgroupids* in the format `level/ID`. Subvolumes have level 0, where `0/` can be omitted, and the corresponding `ID` is the subvolume ID. For example, `0/5` represents the qgroup of the top-level subvolume. Subvolume paths can also be used instead of the `0/ID` representation. Qgroups form a *tree* hierarchy, but a qgroup can have multiple parent qgroups [\[9\]](https://btrfs.readthedocs.io/en/latest/Qgroups.html). Leaf qgroups have level 0, corresponding directly to subvolumes. The `ID` of all higher-level qgroups can be freely specified. Higher-level qgroups contain lower-level qgroups, and same-level groups cannot be nested, but level does not indicate nesting depth. For example, child qgroup `0/5` can be assigned to qgroup `5/100`.

#### Total referenced space and exclusively referenced space

Each qgroup primarily tracks two values: the amount of *total referenced space* and the amount of *exclusively referenced space*. *Total referenced space* refers to the storage space occupied by all data accessible from within the qgroup, while *exclusively referenced space* refers to the storage space occupied by data that is only referenced by **subvolumes** belonging to the qgroup (and not referenced by **subvolumes** outside the qgroup).

#### Enabling/disabling qgroups

Use the following command to enable qgroups for the filesystem containing *path*:

```
# btrfs quota enable path
```

Change `enable` to `disable` to disable qgroups.

> **Warning:** Disabling qgroups will destroy all current qgroups and remove their relationships.

#### Creating/destroying qgroups

Level 0 qgroups corresponding to subvolumes are always automatically created. Even if subvolumes are created before enabling quotas, the corresponding qgroups will be automatically created when quotas are enabled. Similarly, when [deleting subvolumes](configuring-the-file-system.md#deleting-a-subvolume), the corresponding qgroups will be deleted and automatically disassociate from higher-level qgroups that originally contained these qgroups.

Use the following command to create qgroup *qgroupid* in the filesystem containing *path*:

```
# btrfs qgroup create qgroupid path
```

Change `create` to `destroy` to destroy the qgroup. Destroying a qgroup is similar to using `rm -d` to delete a directory — if the qgroup has child qgroups, relationships must be removed first; if only parent qgroups exist, relationships will be automatically removed.

> **Note:** Qgroups corresponding to subvolumes cannot be deleted directly, but should be automatically deleted by directly deleting the subvolume.

#### Assigning/removing child qgroups

Use the following command to assign *src* as the child qgroup of *dst* in the filesystem containing *path*, note that *dst* must be at a higher level than *src*:

```
# btrfs qgroup assign src dst path
```

Change `assign` to `remove` to remove this relationship.

> **Note:** After assigning/removing child qgroups, [#Quota rescan](configuring-the-file-system.md#quota-rescan) may be needed, which is automatically triggered in current versions, but may cause performance overhead. See the [#Quota rescan](configuring-the-file-system.md#quota-rescan) section for details.

#### Limiting/unlimiting qgroups

You can limit the total referenced space or exclusively referenced space of qgroups, or limit both simultaneously. For example, use the following command to limit the **total referenced space** of *qgroupid* to no more than 1G**i**B in the filesystem containing *path*:

```
# btrfs qgroup limit 1G qgroupid path
```

> **Note:** If [enabled compression](configuring-the-file-system.md#enabling-compression), Btrfs currently only supports limiting the space occupied by compressed data.

If *qgroupid* is omitted, it attempts to interpret *path* as a subvolume path. Add the `-e` option (after `limit`) to limit **exclusively referenced space** instead. Change *size* to `none` to remove the limit.

#### Listing qgroups

Use the following command to list all qgroups in the filesystem containing *path*:

```
# btrfs qgroup show path
```

> **Note:** Since `btrfs qgroup show` uses data from disk, `sync` may be needed before displaying accurate statistics. For this purpose, you can add the `--sync` option (after `show`) to first perform a forced synchronization operation on the filesystem containing *path*.

The "Path" column in the output may display some special values with the following meanings:

- `<toplevel>`: Qgroup corresponding to the top-level subvolume.
- `<under deletion>`: The subvolume corresponding to this qgroup has been deleted (its directory has been removed), but the subvolume metadata has not been completely cleaned up.

> **Tip:** You can use `btrfs subvolume sync path subvolid` to wait for complete deletion of subvolumes in the filesystem containing *path* (multiple subvolume IDs can be specified; if none are specified, it waits for all currently pending subvolume deletions in the filesystem to complete). However, note to unmount the subvolume first.

- `<squota space holder>`: (Only applicable to [#Simple quotas (squotas)](configuring-the-file-system.md#simple-quotas-squotas)) The subvolume corresponding to this qgroup has been completely deleted but related statistics are still retained. This is because simple quotas only attribute extents to the subvolume that first allocated them, and while that subvolume has been completely deleted, the extents are still referenced by other subvolumes.

According to your needs, you can add some display options (after `show`). Common options include:

- `-p`: Show parent qgroups.
- `-c`: Show child qgroups.
- `-r`: Show total referenced space limits.
- `-e`: Show exclusively referenced space limits.
- `-f`: Only list qgroups corresponding to the subvolume containing *path*.
- `-F`: Only list qgroups corresponding to the subvolume containing *path* and higher-level qgroups that contain these qgroups.

For more options, please refer to [btrfs-qgroup(8) § show](https://man.archlinux.org/man/btrfs-qgroup.8#show).

#### Quota rescan

[Quota rescan](https://btrfs.readthedocs.io/en/latest/btrfs-qgroup.html#quota-rescan) reads the metadata of all extents in the filesystem and updates the statistics of each qgroup accordingly.

Btrfs qgroups can handle many complex extent sharing and unsharing scenarios (including deletion of subvolumes and child qgroups) while maintaining accurate counts of total referenced space and exclusively referenced space. However, when qgroup relationships change (manual [assignment/removal of child qgroups](configuring-the-file-system.md#assigningremoving-child-qgroups)), due to insufficient recorded data (only recording total referenced space and exclusively referenced space, without explicitly recording which extents belong to shared or exclusive), quota rescan across the entire filesystem is usually required. At this time, qgroups will be marked as "inconsistent", indicating a state that requires quota rescan.

The only exception in the current implementation is when a qgroup's total referenced space equals its exclusively referenced space, meaning all data is exclusive. In this case, when performing assign/remove operations on this subvolume, it only needs to add/subtract this qgroup's referenced space to/from the parent qgroup's total referenced space and exclusively referenced space simultaneously.

Manual [assignment/removal of child qgroups](configuring-the-file-system.md#assigningremoving-child-qgroups) automatically triggers quota rescan (when necessary). However, since quota rescan has high overhead, can only be performed once at a time, and this method cannot wait for the rescan to complete before returning, you can add the `--no-rescan` option (after `assign`/`remove`) to avoid automatic triggering and manually trigger it later.

> **Tip:** After using the `--no-rescan` option for [assignment/removal of child qgroups](configuring-the-file-system.md#assigningremoving-child-qgroups), if quota rescan is needed, a corresponding warning will be displayed. Warnings can also be displayed through [#Listing qgroups](configuring-the-file-system.md#listing-qgroups).

Use the following command to manually trigger quota rescan for the filesystem containing *path*:

```
# btrfs quota rescan path
```

The command returns immediately. Add the `-w` (`--wait`) option (after `rescan`) to wait for the rescan to complete (even if already started) before returning. Use the `-W` (`--wait-norescan`) option to only wait for the currently running rescan to complete. Use the `-s` (`--status`) option to return current progress.

### Simple quotas (squotas)

[Qgroups](configuring-the-file-system.md#quota-groups-qgroups) can handle many complex extent sharing and unsharing scenarios (including deletion of subvolumes and child qgroups) while maintaining accurate counts of total referenced space and exclusively referenced space. However, this flexibility comes at a cost: many computational operations are global in nature, meaning that when extent reference relationships change, they affect the statistics of all qgroups that reference the extent. This can lead to slower transaction commit speeds and unacceptable delays, especially when the number of snapshots increases dramatically.

To address this limitation of qgroups, Btrfs supports a second set of quota semantics: [simple quotas (squotas)](https://btrfs.readthedocs.io/en/latest/Qgroups.html#simple-quotas-squota). Squotas reuse the qgroup API and hierarchical structure model but do not track shared and exclusive usage. Instead, squotas attribute all extents to the subvolume that first allocated them. By introducing a small amount of new metadata records, this allows all accounting decisions to be completed locally in operations involving the allocation or release of data blocks themselves, completely avoiding complex and time-consuming reverse reference resolution processes.

Squotas need to be enabled at the filesystem level by simply adding the `-s` (`--simple`) option (after `enable`) to the [enabling qgroups](configuring-the-file-system.md#enablingdisabling-qgroups) command. Note that if qgroups are already enabled, you need to first [disable qgroups](configuring-the-file-system.md#enablingdisabling-qgroups) and then enable squotas, otherwise it will not take effect [\[10\]](https://elixir.bootlin.com/linux/v6.16/source/fs/btrfs/qgroup.c#L1021-L1022). Due to its simple calculation method, squota mode does not need (and cannot) perform [#Quota rescan](configuring-the-file-system.md#quota-rescan). Apart from these two points, squotas operate exactly the same as qgroups, but the so-called "total referenced space" and "exclusively referenced space" displayed and limited are all values calculated through the method described above (attributing all extents to the subvolume that first allocated them). Since squotas need to record the subvolume that first allocated extents, they only take effect for extents written after enabling. If squotas are enabled on a non-empty filesystem, the statistics will be 0 when first enabled, so only by enabling squota limits on empty subvolumes and then writing data can you ensure accurate statistics.

## Commit interval

The resolution at which data are written to the file system is dictated by Btrfs itself and by system-wide settings. Btrfs defaults to a 30 seconds checkpoint interval in which new data are committed to the file system. This can be changed by appending the `commit` mount option in `/etc/fstab` for the Btrfs partition.

```
LABEL=arch64 / btrfs defaults,compress=zstd,commit=120 0 0
```

System-wide settings also affect commit intervals. They include the files under `/proc/sys/vm/*` and are out-of-scope of this wiki article. The kernel documentation for them is available at <https://docs.kernel.org/admin-guide/sysctl/vm.html>.

## SSD TRIM

A Btrfs file system is able to free unused blocks from an SSD drive supporting the TRIM command. Asynchronous discard support is available with mount option `discard=async`, and is enabled by default as of [linux](https://archlinux.org/packages/?name=linux) 6.2. Freed extents are not discarded immediately, but grouped together and trimmed later by a separate worker thread, improving commit latency.

Asynchronous discard can safely be used alongside periodic trim [\[11\]](https://lists.fedoraproject.org/archives/list/devel@lists.fedoraproject.org/thread/MLZIPQUXMJFRVSFJS6B2ACDKTYNSX3AX/).

More information about enabling and using TRIM can be found in [Solid state drive#TRIM](../Solid_state_drive.md#trim).
