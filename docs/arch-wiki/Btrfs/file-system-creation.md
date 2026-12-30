---
title: "Btrfs: File system creation"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Btrfs#File_system_creation"
license: "GFDL-1.3-or-later"
categories: ["File systems"]
revision: 887521
updated: "2026-10-11"
part_of: "Btrfs.md"
---

# Btrfs: File system creation

The following shows how to create a new Btrfs [file system](../File_systems.md). To convert an Ext3/4 partition to Btrfs, see [#Ext3/4 to Btrfs conversion](tips-and-tricks.md#ext34-to-btrfs-conversion). To use a partitionless setup, see [#Partitionless Btrfs disk](tips-and-tricks.md#partitionless-btrfs-disk).

See [mkfs.btrfs(8)](https://man.archlinux.org/man/mkfs.btrfs.8) for more information.

## File system on a single device

To create a Btrfs file system on partition `/dev/partition`:

```
# mkfs.btrfs -L mylabel /dev/partition
```

The Btrfs default nodesize for metadata is 16 KiB, while the default sectorsize for data is equal to page size and autodetected. To use a larger nodesize for metadata (must be a multiple of sectorsize, up to 64 KiB is allowed), specify a value for the `nodesize` via the `-n` switch as shown in this example using 32 KiB blocks:

```
# mkfs.btrfs -L mylabel -n 32k /dev/partition
```

> **Note:** According to [mkfs.btrfs(8) § OPTIONS](https://man.archlinux.org/man/mkfs.btrfs.8#OPTIONS), "\[a\] smaller node size increases fragmentation but leads to taller b-trees which in turn leads to lower locking contention. Higher node sizes give better packing and less fragmentation at the cost of more expensive memory operations while updating the metadata blocks".

## Multi-device file system

> **Warning:**
> - The RAID 5 and RAID 6 modes of Btrfs are fatally flawed, and should not be used for "anything but testing with throw-away data." [List of known problems and partial workarounds](https://lore.kernel.org/linux-btrfs/20200627032414.GX10769@hungrycats.org/). See [btrfs(5) § RAID56 STATUS AND RECOMMENDED PRACTICES](https://man.archlinux.org/man/btrfs.5#RAID56_STATUS_AND_RECOMMENDED_PRACTICES) for status updates.
> - By default, [systemd](../Systemd.md) disables [CoW](configuring-the-file-system.md#copy-on-write-cow) for `/var/log/journal`, which can cause data corruption on RAID 1 (see [#Disabling CoW](configuring-the-file-system.md#disabling-cow)). To prevent this, create an empty file `/etc/tmpfiles.d/journal-nocow.conf` to override `/usr/lib/tmpfiles.d/journal-nocow.conf` (see [tmpfiles.d(5) § CONFIGURATION DIRECTORIES AND PRECEDENCE](https://man.archlinux.org/man/tmpfiles.d.5#CONFIGURATION_DIRECTORIES_AND_PRECEDENCE)).

Multiple devices can be used to create a RAID. Supported RAID levels include RAID 0, RAID 1, RAID 10, RAID 5 and RAID 6, see [Btrfs Profiles](https://btrfs.readthedocs.io/en/latest/mkfs.btrfs.html#profiles) for the options. The RAID levels can be configured separately for data and metadata using the `-d` and `-m` options respectively. By default, the data has one copy (`single`) and the metadata is mirrored (`raid1`). This is similar to creating a [JBOD configuration](https://en.wikipedia.org/wiki/JBOD), where disks are seen as one file system, but files are not duplicated. See [Btrfs Volume management](https://btrfs.readthedocs.io/en/latest/Volume-management.html),[btrfs-device(8)](https://man.archlinux.org/man/btrfs-device.8) and [mkfs.btrfs(8) § MULTIPLE DEVICES](https://man.archlinux.org/man/mkfs.btrfs.8#MULTIPLE_DEVICES) for more information about how to create a Btrfs RAID volume.

```
# mkfs.btrfs -d single -m raid1 /dev/part1 /dev/part2 ...
```

You must include either the `udev` hook, `systemd` hook or the `btrfs` hook in `/etc/mkinitcpio.conf` in order to use multiple Btrfs devices in a pool. See the [Mkinitcpio#Common hooks](../Mkinitcpio.md) article for more information.

Once the file system is created, it is advised to run the following command to scan for multi-device Btrfs file systems and register them, allowing to mount the multi-device file system by specifying only one member:

```
# btrfs device scan
```

> **Note:**
> - It is possible to add devices to a multiple-device file system later on. See the [Btrfs Volume management](https://btrfs.readthedocs.io/en/latest/Volume-management.html) for more information.
> - Devices can be of different sizes. However, if one drive in a RAID configuration is bigger than the others, this extra space will not be used.
> - Some [boot loaders](../Arch_boot_process.md#boot-loader) such as [Syslinux](../Syslinux.md) do not support multi-device file systems.
> - Btrfs does not automatically read from the fastest device, so mixing different kinds of disks results in inconsistent performance. See [\[1\]](https://stackoverflow.com/a/55408367) for details.

See [#RAID](usage.md#raid) for advice on maintenance specific to multi-device Btrfs file systems.

### Profiles

Btrfs uses the concept of [profiles](https://btrfs.readthedocs.io/en/latest/mkfs.btrfs.html#profiles) to configure mirroring, parity, and striping. In standard [RAID](https://en.wikipedia.org/wiki/RAID) terminology, this is called *RAID level*. Profiles for metadata (the `-m` option of [mkfs.btrfs(8)](https://man.archlinux.org/man/mkfs.btrfs.8)) and data (the `-d` option of [mkfs.btrfs(8)](https://man.archlinux.org/man/mkfs.btrfs.8)) may be different for the same Btrfs file system.

Some notable profiles:

- **single**: No mirroring, no striping, no parity, enables mapping several devices to a single file system, called `LINEAR` in [mdadm](../RAID.md) terminology.
- **raid0**: No mirroring, striping, no parity, enables parallel access between devices, but not limited to same-size devices like traditional [mdadm](../RAID.md) RAID.
- **raid1**: Mirroring, no striping, no parity, enables recovering from one drive failure.
