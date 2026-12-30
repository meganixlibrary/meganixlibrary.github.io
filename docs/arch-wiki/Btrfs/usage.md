---
title: "Btrfs: Usage"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Btrfs#Usage"
license: "GFDL-1.3-or-later"
categories: ["File systems"]
revision: 887521
updated: "2026-10-11"
part_of: "Btrfs.md"
---

# Btrfs: Usage

## Swap file

> **Note:** There are some limitations of the implementation in Btrfs and Linux swap subsystem [\[12\]](https://btrfs.readthedocs.io/en/latest/btrfs-man5.html#swapfile-support):
> - Swap files on file systems spanning multiple devices are not supported
> - Data [profile](file-system-creation.md#profiles) must be `single`
> - Snapshots cannot be created for subvolumes containing active swap files
> - Swap files must be pre-allocated (i.e., no holes)
> - Copy-on-write must be [disabled](configuring-the-file-system.md#disabling-cow) individually for swap files (i.e., swap files must have the NOCOW attribute)
>
> The last two limitations for swap files are automatically handled by the `btrfs filesystem mkswapfile` command.

For general information about swap files, see [Swap#Swap file](../Swap.md#swap-file).

To properly create a swap file on Btrfs, first [create a subvolume](configuring-the-file-system.md#creating-a-subvolume) to store the swap file, as snapshots cannot be created for that subvolume afterwards. For example, create the `/swap` subvolume:

```
# btrfs subvolume create /swap
```

> **Tip:** Consider [creating the subvolume](configuring-the-file-system.md#creating-a-subvolume) directly below the top-level subvolume, then [mount](configuring-the-file-system.md#mounting-subvolumes) it to `/swap` (or any other accessible location).

Create a 4 G**i**B swap file `swapfile` in `/swap/`:

```
# btrfs filesystem mkswapfile --size 4g --uuid clear /swap/swapfile
```

The `--size` option specifies the swap file size, with a default of 2 GiB and minimum of 40 KiB.

Activate the swap file:

```
# swapon /swap/swapfile
```

Finally, edit the [fstab](../Fstab.md) configuration to add an entry for the swap file:

`/etc/fstab`
```
/swap/swapfile none swap defaults 0 0
```

For additional information, see [fstab#Usage](../Fstab.md#usage).

For more information about removing swap files and other details, see [Swap#Swap file](../Swap.md#swap-file).

> **Tip:** To use hibernation functionality, in addition to configuring the swap file, you need to complete additional steps described in [Power management/Suspend and hibernate](../Power_management/Suspend_and_hibernate.md).

## Displaying used/free space

General linux userspace tools such as [df(1)](https://man.archlinux.org/man/df.1) will inaccurately report free space on a Btrfs partition as they do not account for both file and metadata usage. It is recommended to use `btrfs filesystem usage` to query Btrfs partitions. For example, for a full breakdown of device allocation and usage stats:

```
# btrfs filesystem usage /
```

> **Note:** `btrfs filesystem usage` and `btrfs filesystem df` show inaccurate results if `RAID5` or `RAID6` [profile](file-system-creation.md#profiles) coexist with other profiles in the same filesystem (e.g. metadata using `DUP` while data uses `RAID5`) [\[13\]](https://btrfs.readthedocs.io/en/latest/btrfs-man5.html#missing-incomplete-support).

Alternatively, `btrfs filesystem df` allows a quick check on usage of allocated space without the requirement to run as root:

```
$ btrfs filesystem df /
```

See [\[14\]](https://archive.kernel.org/oldwiki/btrfs.wiki.kernel.org/index.php/FAQ.html#How_much_free_space_do_I_have.3F) for more information.

The same limitations apply to tools which analyze space usage for some subset of the file system, such as [du(1)](https://man.archlinux.org/man/du.1) or [ncdu(1)](https://man.archlinux.org/man/ncdu.1), as they do not consider [#Copy-on-Write (CoW)](configuring-the-file-system.md#copy-on-write-cow) or transparent [#Compression](configuring-the-file-system.md#compression). Instead, see [btdu](https://aur.archlinux.org/packages/btdu/) (AUR) and [compsize](configuring-the-file-system.md#view-compression-types-and-ratios) for Btrfs-aware alternatives.

## Defragmentation

Btrfs supports online defragmentation through the mount option `autodefrag`; see [btrfs(5) § MOUNT OPTIONS](https://man.archlinux.org/man/btrfs.5#MOUNT_OPTIONS). To manually defragment your root (not descending to subvolumes, mount points and directory symlinks), use:

```
# btrfs filesystem defragment -r /
```

> **Warning:** Defragmenting will break up the reflinks of [#Copy-on-Write (CoW)](configuring-the-file-system.md#copy-on-write-cow) data (for example files copied with `cp`, [#Snapshots](usage.md#snapshots) or [deduplicated](usage.md#deduplication) data). This may cause considerable increase of space usage depending on the broken up reflinks [\[15\]](https://btrfs.readthedocs.io/en/latest/btrfs-filesystem.html#subcommand).

> **Note:** Directory arguments without `-r` do not defragment files recursively but will defragment certain internal trees (extent tree and the subvolume tree). This has been confusing and could be removed in the future.

> **Tip:** You can specify compression at the same time using options `-c` and `-L`; see [#For existing files](configuring-the-file-system.md#for-existing-files).

## RAID

Btrfs offers native "RAID" for [#Multi-device file systems](file-system-creation.md#multi-device-file-system). Notable features which set Btrfs RAID apart from [mdadm](../RAID.md) are self-healing redundant arrays and online balancing. See [the Btrfs wiki page](https://archive.kernel.org/oldwiki/btrfs.wiki.kernel.org/index.php/Using_Btrfs_with_Multiple_Devices.html) for more information. The Btrfs sysadmin page also [has a section](https://archive.kernel.org/oldwiki/btrfs.wiki.kernel.org/index.php/SysadminGuide.html#RAID_and_data_replication) with some more technical background.

> **Warning:** Parity RAID (RAID 5/6) code has multiple serious data-loss bugs in it. See the Btrfs Wiki's [RAID5/6 page](https://btrfs.readthedocs.io/en/latest/btrfs-man5.html#raid56-status-and-recommended-practices) and a bug report on [linux-btrfs mailing list](https://lore.kernel.org/linux-btrfs/8695beeb-f991-28c4-cf6b-8c92339e468f@inwind.it/) for more detailed information. In June 2020, somebody posted a [comprehensive list of current issues](https://lore.kernel.org/linux-btrfs/20200627030614.GW10769@hungrycats.org/) and a [helpful recovery guide](https://lore.kernel.org/linux-btrfs/20200627032414.GX10769@hungrycats.org/).

### Scrub

The [btrfs-scrub(8) § DESCRIPTION](https://man.archlinux.org/man/btrfs-scrub.8#DESCRIPTION) manual states:

Scrub is a validation pass over all filesystem data and metadata that detects data checksum errors, basic super block errors, basic metadata block header errors, and disk read errors.

Scrub is done on a per-device base, if a device is specified to btrfs scrub start, then only that device will be scrubbed.

While any [subvolume](configuring-the-file-system.md#subvolumes) can be mounted separately and the `scrub` action pointed to its path, it will always validate the whole device the subvolume resides on.

> **Note:** A running scrub process will prevent the system from suspending, see [this thread](https://lore.kernel.org/linux-btrfs/20140227190656.GA28338@merlins.org/) for details.

#### Start manually

To start a (background) scrub on the file system which contains `/`:

```
# btrfs scrub start /
```

To check the status of a running scrub:

```
# btrfs scrub status /
```

#### Start with a service or timer

The [btrfs-progs](https://archlinux.org/packages/?name=btrfs-progs) package brings the `btrfs-scrub@.timer` unit for monthly scrubbing the specified mountpoint. [Enable](../Help/Reading.md#control-of-systemd-units) the timer with an escaped path, e.g. `btrfs-scrub@-.timer` for `/` and `btrfs-scrub@home.timer` for `/home`. You can use `systemd-escape -p /path/to/mountpoint` to escape the path; see [systemd-escape(1)](https://man.archlinux.org/man/systemd-escape.1) for details.

You can also run the scrub by [starting](../Help/Reading.md#control-of-systemd-units) `btrfs-scrub@.service` (with the same encoded path). The advantage of this over `btrfs scrub` (as the root user) is that the results of the scrub will be logged in the [systemd journal](../Systemd/Journal.md).

On large NVMe drives with insufficient cooling (e.g. in a laptop), scrubbing can read the drive fast enough and long enough to get it very hot. If you are running scrubs with systemd, you can easily limit the rate of scrubbing with the `IOReadBandwidthMax` option described in [systemd.resource-control(5)](https://man.archlinux.org/man/systemd.resource-control.5) by using a [drop-in file](../Systemd.md#drop-in-files).

### Balance

"A balance passes all data in the file system through the allocator again. It is primarily intended to rebalance the data in the file system across the devices when a device is added or removed. A balance will regenerate missing copies for the redundant RAID levels, if a device has failed." [\[16\]](https://btrfs.readthedocs.io/en/latest/Glossary.html) See [Upstream FAQ page](https://archive.kernel.org/oldwiki/btrfs.wiki.kernel.org/index.php/FAQ.html#What_does_.22balance.22_do.3F).

On a single-device filesystem, a balance may be also useful for (temporarily) reducing the amount of allocated but unused (meta)data chunks. Sometimes this is needed for fixing ["file system full" issues](https://archive.kernel.org/oldwiki/btrfs.wiki.kernel.org/index.php/FAQ.html#Help.21_Btrfs_claims_I.27m_out_of_space.2C_but_it_looks_like_I_should_have_lots_left.21).

```
# btrfs balance start --bg /
# btrfs balance status /
```

## Snapshots

"A snapshot is simply a subvolume that shares its data (and metadata) with some other subvolume, using Btrfs's COW capabilities." See [Btrfs Wiki SysadminGuide#Snapshots](https://archive.kernel.org/oldwiki/btrfs.wiki.kernel.org/index.php/SysadminGuide.html#Snapshots) and [the Btrfs documentation](https://btrfs.readthedocs.io/en/latest/Subvolumes.html) for details.

To create a snapshot:

```
# btrfs subvolume snapshot source [dest/]name
```

To create a readonly snapshot, add the `-r` flag. To create a writable version of a readonly snapshot, simply create a snapshot of it.

> **Note:**
> - It is possible for a snapshot to be converted in-place from readonly to writeable with `btrfs property set -f -ts '/path/to/snapshot' ro false`. However, this is not recommended because it [causes issues](https://lore.kernel.org/linux-btrfs/06e92a0b-e71b-eb21-edb5-9d2a5513b718@gmail.com/) with any future incremental send/receive. Making a new writeable snapshot prevents such issues.
> - Snapshots are not recursive. Every nested subvolume will be an empty directory inside the snapshot.

## Send/receive

A subvolume can be sent to stdout or a file using the `send` command. This is usually most useful when piped to a Btrfs `receive` command. For example, to send a snapshot named `/root_backup` (perhaps of a snapshot you made of `/` earlier) to `/backup`, you would do the following:

```
# btrfs send /root_backup | btrfs receive /backup
```

The snapshot that is sent *must* be readonly. The above command is useful for copying a subvolume to an external device (e.g. a USB disk mounted at `/backup` above).

The subvolume will be created on the receiving end. It does not need to be created manually.

Another example which creates: `/mnt/arch-v2/subvolumes/@var`:

```
# btrfs send --proto 2 --compressed-data '/mnt/arch/snapshots/@var' | btrfs receive '/mnt/arch-v2/subvolumes/'
```

The parameters `--proto 2` and `--compressed-data` used in the example might be useful for more efficient sending (assumes compressed data).

You can also send only the difference between two snapshots. For example, if you have already sent a copy of `root_backup` above and have made a new readonly snapshot on your system named `root_backup_new`, then to send only the incremental difference to `/backup`, do:

```
# btrfs send -p /root_backup /root_backup_new | btrfs receive /backup
```

Now, a new subvolume named `root_backup_new` will be present in `/backup`.

See [Btrfs Wiki's Incremental Backup page](https://archive.kernel.org/oldwiki/btrfs.wiki.kernel.org/index.php/Incremental_Backup.html) and [#Incremental backup to external drive](tips-and-tricks.md#incremental-backup-to-external-drive) on how to use this for incremental backups and for tools that automate the process.

## Deduplication

Using copy-on-write, Btrfs is able to copy files or whole subvolumes without actually copying the data. However, whenever a file is altered, a new *proper* copy is created. Deduplication takes this a step further by actively identifying blocks of data which share common sequences and combining them into an extent with the same copy-on-write semantics.

Tools dedicated to deduplicate a Btrfs formatted partition include [duperemove](https://archlinux.org/packages/?name=duperemove) and [bees](https://archlinux.org/packages/?name=bees). One may also want to merely deduplicate data on a file based level instead using e.g. [rmlint-git](https://aur.archlinux.org/packages/rmlint-git/) (AUR), [rdfind](https://archlinux.org/packages/?name=rdfind), [jdupes](https://archlinux.org/packages/?name=jdupes) or [dduper-git](https://aur.archlinux.org/packages/dduper-git/) (AUR). For an overview of available features of those programs and additional information, have a look at the [upstream Wiki entry](https://btrfs.readthedocs.io/en/latest/Deduplication.html).

### Bees

[Bees](https://github.com/Zygo/bees) is a root daemon that deduplicates Btrfs filesystem on the block level, ignoring the actual layout of files and subvolumes. As a result, it can deduplicate files between different users without them noticing, also deduplicate between the system files and podman containers, and deduplicate identical parts of files that are partially different.

To run [bees](https://archlinux.org/packages/?name=bees), install it and configure. One instance of bees works with a single filesystem, so to process multiple filesystems you need to run multiple instances of bees with different config files. In `/etc/bees/` create a copy of `beesd.conf.sample` with arbitrary name ending in .conf: `beesd_myroot.conf`. Edit it. You must provide the UUID of the filesystem you want to deduplicate (find it with `lsblk -f` as root). You must also decide how much RAM this instance of Bees will take. The value affects the minimum size of duplicate blocks Bees will detect. See comments in the config file for examples. Write the value into DB_SIZE variable.

[Start/enable](../Help/Reading.md#control-of-systemd-units) the Bees `beesd@aaaa-bbbb-cccc-dddd.service`, where the `aaaa-bbbb-cccc-dddd` qualifier is the UUID. See its logs with [journalctl](../Systemd/Journal.md) if needed.

> **Note:** Bees can not deduplicate files that have been snapshotted **if** those snapshots had been made when Bees was not running. Running Bees on a fully snapshotted filesystem with lead to increase of used space instead of decrease. Delete all existing snapshots before of after starting Bees, and make new snapshots afterwards as needed. If you make automatic snapshots after boot, make sure the snapshots are taken after Bees has been *fully* started. Also, stop Bees while making large balancing operations on the filesystem, such as adding or replacing a drive in RAID.[\[17\]](https://zygo.github.io/bees/gotchas.html)

## Resizing

> **Warning:** To avoid data loss, ensure that you back up your data before you begin any resizing task.

You can grow a file system to the maximum space available on the device, or specify an exact size. Ensure that you grow the size of the device or logical volume before you attempt to increase the size of the file system. When specifying an exact size for the file system on a device, either increasing or decreasing, ensure that the new size satisfies the following conditions:

- The new size must be greater than the size of the existing data; otherwise, data loss occurs.
- The new size must be equal to or less than the current device size because the file system size cannot extend beyond the space available.

> **Note:** If you plan to also decrease the size of the logical volume that holds the file system, ensure that you decrease the size of the file system before you attempt to decrease the size of the device or logical volume.

To extend the file system size to the maximum available size of the device:

```
# btrfs filesystem resize max /
```

To extend the file system to a specific size:

```
# btrfs filesystem resize size /
```

Replace `size` with the desired size in bytes. You can also specify units on the value, such as K (kibibytes), M (mebibytes), or G (gibibytes). Alternatively, you can specify an increase or decrease to the current size by prefixing the value with a plus (+) or a minus (-) sign, respectively:

```
# btrfs filesystem resize +size /
# btrfs filesystem resize -size /
```
