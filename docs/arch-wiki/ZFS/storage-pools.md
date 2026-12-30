---
title: "ZFS: Storage pools"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/ZFS#Storage_pools"
license: "GFDL-1.3-or-later"
categories: ["File systems", "Oracle"]
revision: 884341
updated: "2026-09-04"
part_of: "ZFS.md"
---

# ZFS: Storage pools

It is not necessary to partition the drives before creating the ZFS filesystem. It is recommended to point ZFS at an entire disk (ie. `/dev/sdx` rather than `/dev/sdx1`), which will [automatically create a GPT (GUID Partition Table)](https://www.reddit.com/r/zfs/comments/667na0/zfs_on_raw_or_gpt/dgh0l9t/) and add an 8 MB reserved partition at the end of the disk for legacy bootloaders. However, you can specify a partition or a file within an existing filesystem, if you wish to create multiple volumes with different redundancy properties.

> **Note:** If some or all device have been used in a software RAID set it is paramount to [erase any old RAID configuration information](../RAID.md#prepare-the-devices).

> **Warning:** For [Advanced Format](../Advanced_Format.md) disks with 4 KiB sector size, an `ashift` of `12` is recommended for best performance. Advanced Format disks emulate a sector size of 512 bytes for compatibility with legacy systems, this causes ZFS to sometimes use an `ashift` option number that is not ideal. Once the pool has been created, the only way to change the `ashift` option is to recreate the pool. Using an `ashift` of `12` would also decrease available capacity. See the OpenZFS FAQ: [Performance Considerations](https://openzfs.github.io/openzfs-docs/Project%20and%20Community/FAQ.html#performance-considerations), [Advanced Format Disks](https://openzfs.github.io/openzfs-docs/Project%20and%20Community/FAQ.html#advanced-format-disks), and [ZFS and Advanced Format disks](https://web.archive.org/web/20170913063528/https://wiki.illumos.org/display/illumos/ZFS+and+Advanced+Format+disks).

## Identify disks

OpenZFS recommends using device IDs when creating ZFS storage pools of less than 10 devices[\[2\]](https://openzfs.github.io/openzfs-docs/Project%20and%20Community/FAQ.html#selecting-dev-names-when-creating-a-pool-linux). Use [Persistent block device naming#by-id and by-path](../Persistent_block_device_naming.md#by-id-and-by-path) to identify the list of drives to be used for ZFS pool.

The disk IDs should look similar to the following:

`$ ls -lh /dev/disk/by-id/`
```
lrwxrwxrwx 1 root root  9 Aug 12 16:26 ata-ST3000DM001-9YN166_S1F0JKRR -> ../../sdc
lrwxrwxrwx 1 root root  9 Aug 12 16:26 ata-ST3000DM001-9YN166_S1F0JTM1 -> ../../sde
lrwxrwxrwx 1 root root  9 Aug 12 16:26 ata-ST3000DM001-9YN166_S1F0KBP8 -> ../../sdd
lrwxrwxrwx 1 root root  9 Aug 12 16:26 ata-ST3000DM001-9YN166_S1F0KDGY -> ../../sdb
```

> **Warning:** If you create zpools using device names (e.g. `/dev/sda`,`/dev/sdb`,...) ZFS might not be able to detect zpools intermittently on boot.

### Using GPT labels

Disk labels and UUID can also be used for ZFS mounts by using [GPT](../Partitioning.md#guid-partition-table) partitions. ZFS drives have labels but Linux is unable to read them at boot. Unlike [MBR](../Partitioning.md#master-boot-record) partitions, GPT partitions directly support both UUID and labels independent of the format inside the partition. Partitioning rather than using the whole disk for ZFS offers two additional advantages. The OS does not generate bogus partition numbers from whatever unpredictable data ZFS has written to the partition sector, and if desired, you can easily over provision SSD drives, and slightly over provision spindle drives to ensure that different models with slightly different sector counts can zpool replace into your mirrors. This is a lot of organization and control over ZFS using readily available tools and techniques at almost zero cost.

Use [gdisk](../Partitioning.md#guid-partition-table) to partition the all or part of the drive as a single partition. gdisk does not automatically name partitions so if partition labels are desired use gdisk command "c" to label the partitions. Some reasons you might prefer labels over UUID are: labels are easy to control, labels can be titled to make the purpose of each disk in your arrangement readily apparent, and labels are shorter and easier to type. These are all advantages when the server is down and the heat is on. GPT partition labels have plenty of space and can store most international characters [wikipedia:GUID_Partition_Table#Partition_entries](https://en.wikipedia.org/wiki/GUID_Partition_Table#Partition_entries) allowing large data pools to be labeled in an organized fashion.

Drives partitioned with GPT have labels and UUID that look like this.

`$ ls -l /dev/disk/by-partlabel`
```
lrwxrwxrwx 1 root root 10 Apr 30 01:44 zfsdata1 -> ../../sdd1
lrwxrwxrwx 1 root root 10 Apr 30 01:44 zfsdata2 -> ../../sdc1
lrwxrwxrwx 1 root root 10 Apr 30 01:59 zfsl2arc -> ../../sda1
```

`$ ls -l /dev/disk/by-partuuid`
```
lrwxrwxrwx 1 root root 10 Apr 30 01:44 148c462c-7819-431a-9aba-5bf42bb5a34e -> ../../sdd1
lrwxrwxrwx 1 root root 10 Apr 30 01:59 4f95da30-b2fb-412b-9090-fc349993df56 -> ../../sda1
lrwxrwxrwx 1 root root 10 Apr 30 01:44 e5ccef58-5adf-4094-81a7-3bac846a885f -> ../../sdc1
```

> **Tip:** To minimize typing and copy/paste errors, set a local variable with the target PARTUUID: `$ UUID=$(lsblk --noheadings --output PARTUUID /dev/sdXY)`

## Creating ZFS pools

To create a ZFS pool:

```
# zpool create -f -m <mount> <pool> [raidz(2|3)|mirror] <ids>
```

> **Tip:** One may want to read [#Advanced Format disks](storage-pools.md#advanced-format-disks) first as it may be recommended to set `ashift` on pool creation.

- **create**: subcommand to create the pool.

- **-f**: Force creating the pool. This is to overcome the "EFI label error". See [#Does not contain an EFI label](troubleshooting.md#does-not-contain-an-efi-label).
- **-m**: The mount point of the pool. If this is not specified, then the pool will be mounted to `/<pool>`.
- **pool**: This is the name of the pool.
- **raidz(2|3)|mirror**: This is the type of virtual device that will be created from the list of devices. Raidz is a single disk of parity (similar to raid5), raidz2 for 2 disks of parity (similar to raid6) and raidz3 for 3 disks of parity. Also available is **mirror**, which is similar to raid1 or raid10, but is not constrained to just 2 device. If not specified, each device will be added as a vdev which is similar to raid0. After creation, a device can be added to each single drive vdev to turn it into a mirror, which can be useful for migrating data.
- **ids**: The [ID's](../Persistent_block_device_naming.md#by-id-and-by-path) of the drives or partitions that to include into the pool.

Create pool with single raidz vdev:

```
# zpool create -f -m /mnt/data bigdata \
               raidz \
                  ata-ST3000DM001-9YN166_S1F0KDGY \
                  ata-ST3000DM001-9YN166_S1F0JKRR \
                  ata-ST3000DM001-9YN166_S1F0KBP8 \
                  ata-ST3000DM001-9YN166_S1F0JTM1
```

Create pool with two mirror vdevs:

```
# zpool create -f -m /mnt/data bigdata \
               mirror \
                  ata-ST3000DM001-9YN166_S1F0KDGY \
                  ata-ST3000DM001-9YN166_S1F0JKRR \
               mirror \
                  ata-ST3000DM001-9YN166_S1F0KBP8 \
                  ata-ST3000DM001-9YN166_S1F0JTM1
```

### Advanced Format disks

At pool creation, **ashift=12** should always be used, except with SSDs that have 8k sectors where **ashift=13** is correct. A vdev of 512 byte disks using 4k sectors will not experience performance issues, but a 4k disk using 512 byte sectors will. Since **ashift** cannot be changed after pool creation, even a pool with only 512 byte disks should use 4k because those disks may need to be replaced with 4k disks or the pool may be expanded by adding a vdev composed of 4k disks. Because correct detection of 4k disks is not reliable, `-o ashift=12` should always be specified during pool creation. See the [OpenZFS FAQ](https://openzfs.github.io/openzfs-docs/Project%20and%20Community/FAQ.html#advanced-format-disks) for more details.

> **Tip:** Use [lsblk(8)](https://man.archlinux.org/man/lsblk.8) (part of [util-linux](https://archlinux.org/packages/?name=util-linux)) to list device sector sizes: `lsblk -o +PHY-SEC`

Create pool with ashift=12 and single raidz vdev:

```
# zpool create -f -o ashift=12 -m /mnt/data bigdata \
               raidz \
                  ata-ST3000DM001-9YN166_S1F0KDGY \
                  ata-ST3000DM001-9YN166_S1F0JKRR \
                  ata-ST3000DM001-9YN166_S1F0KBP8 \
                  ata-ST3000DM001-9YN166_S1F0JTM1
```

### GRUB-compatible pool creation

By default, *zpool create* enables all features on a pool. If `/boot` resides on ZFS when using [GRUB](../GRUB.md) you must only enable features supported by GRUB otherwise GRUB will not be able to read the pool. ZFS includes compatibility files (see `/usr/share/zfs/compatibility.d`) to assist in creating pools at specific feature sets, of which grub2 is an option.

You can create a pool with only the compatible features enabled:

```
# zpool create -o compatibility=grub2 $POOL_NAME $VDEVS
```

## Verifying pool status

If the command is successful, there will be no output. Using the [mount](../File_systems.md#mount-a-file-system) command will show that the pool is mounted. Using `zpool status` will show that the pool has been created:

`# zpool status -v`
```
  pool: bigdata
 state: ONLINE
 scan: none requested
config:

        NAME                                       STATE     READ WRITE CKSUM
        bigdata                                    ONLINE       0     0     0
          -0                                       ONLINE       0     0     0
            ata-ST3000DM001-9YN166_S1F0KDGY-part1  ONLINE       0     0     0
            ata-ST3000DM001-9YN166_S1F0JKRR-part1  ONLINE       0     0     0
            ata-ST3000DM001-9YN166_S1F0KBP8-part1  ONLINE       0     0     0
            ata-ST3000DM001-9YN166_S1F0JTM1-part1  ONLINE       0     0     0

errors: No known data errors
```

At this point it would be good to reboot the machine to ensure that the ZFS pool is mounted at boot. It is best to deal with all errors before transferring data.

## Importing a pool created by id

Eventually a pool may fail to auto mount and you need to import to bring your pool back. Take care to avoid the most obvious solution.

> **Warning:** Do not run `zpool import pool`! This will import your pools using `/dev/sd?` which will lead to problems the next time you rearrange your drives. This may be as simple as rebooting with a USB drive left in the machine.

Adapt one of the following commands to import your pool so that pool imports retain the persistence they were created with:

```
# zpool import -d /dev/disk/by-id bigdata
# zpool import -d /dev/disk/by-partlabel bigdata
# zpool import -d /dev/disk/by-partuuid bigdata
```

> **Note:** Use the `-l` flag when importing a pool that contains [encrypted datasets keys](datasets.md#native-encryption), e.g.:
> ```
> # zpool import -l -d /dev/disk/by-id bigdata
> ```

Finally check the state of the pool:

```
# zpool status -v bigdata
```

## Destroy a storage pool

ZFS makes it easy to destroy a mounted storage pool, removing all metadata about the ZFS device.

> **Warning:** This command destroys **any data** containing in the pool and/or dataset.

To destroy the pool:

```
# zpool destroy <pool>
```

To destroy a dataset:

```
# zfs destroy <pool>/<dataset>
```

And now when checking the status:

`# zpool status`
```
no pools available
```

## Exporting a storage pool

If a storage pool is to be used on another system, it will first need to be exported. It is also necessary to export a pool if it has been imported from the archiso as the hostid is different in the archiso as it is in the booted system. The zpool command will refuse to import any storage pools that have not been exported. It is possible to force the import with the `-f` argument, but this is considered bad form.

Any attempts made to import an un-exported storage pool will result in an error stating the storage pool is in use by another system. This error can be produced at boot time abruptly abandoning the system in the busybox console and requiring an archiso to do an emergency repair by either exporting the pool, or adding the `zfs_force=1` to the kernel boot parameters (which is not ideal). See [#On boot the zfs pool does not mount stating: "pool may be in use from other system"](troubleshooting.md#on-boot-the-zfs-pool-does-not-mount-stating-pool-may-be-in-use-from-other-system).

To export a pool:

```
# zpool export <pool>
```

## Extending an existing zpool

A device (a partition or a disk) can be added to an existing zpool:

```
# zpool add <pool> <device-id>
```

To import a pool which consists of multiple devices:

```
# zpool import -d <device-id-1> -d <device-id-2> <pool>
```

or simply:

```
# zpool import -d /dev/disk-by-id/ <pool>
```

## Attaching a device to (create) a mirror

A device (a partition or a disk) can be attached aside an existing device to be its mirror (similar to RAID 1):

```
# zpool attach <pool> <device-id|mirror> <new-device-id>
```

You can attach the new device to an already existing mirror vdev (e.g. to upgrade from a 2-device to a 3-device mirror) or [attach it to single device to create a new mirror vdev](https://askubuntu.com/a/1303462).

## Renaming a zpool

Renaming a zpool that is already created is accomplished in 2 steps:

```
# zpool export oldname
# zpool import oldname newname
```

## Setting a different mount point

The mount point for a given zpool can be moved at will with one command:

```
# zfs set mountpoint=/foo/bar poolname
```

## Upgrade zpools

When using a newer `zfs` module, zpools may display an upgrade indication:

`$ zpool status -v`
```
pool: bigdata
state: ONLINE
status: Some supported features are not enabled on the pool. The pool can still be used, but some features are unavailable.
action: Enable all features using 'zpool upgrade'. Once this is done, the pool may no longer be accessible by software that does not support the features. See zpool-features(5) for details.
```

> **Note:**
> - Lower version `zfs` modules will not be able to import a zpool of a higher version.
> - When dealing with important data, one may want to create a [backup](../System_maintenance.md#backup) prior running a `zpool upgrade`.

To upgrade the version of zpool *bigdata*:

```
# zpool upgrade bigdata
```

To upgrade the version of all zpools:

```
# zpool upgrade -a
```
