---
title: "Btrfs: Tips and tricks"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Btrfs#Tips_and_tricks"
license: "GFDL-1.3-or-later"
categories: ["File systems"]
revision: 887521
updated: "2026-10-11"
part_of: "Btrfs.md"
---

# Btrfs: Tips and tricks

## Checksums

[CRC32C checksums](https://btrfs.readthedocs.io/en/latest/Checksumming.html) for data and metadata are used by default. A different hash (supported options CRC32C, XXHASH64, SHA256, Blake2b) can be configured on file system creation only. If considering what hash to use, [btrfs-progs-git](https://aur.archlinux.org/packages/btrfs-progs-git/) (AUR) provides the additional Btrfs *hash-speedtest* utility to benchmark options. Even if one rather prefers the stable [btrfs-progs](https://archlinux.org/packages/?name=btrfs-progs) repository release, it can be useful to test prior to file system creation.

Alternatively, a manual benchmark for XXHASH can be done by executing `xxhsum -b` from package [xxhash](https://archlinux.org/packages/?name=xxhash) and comparing it with separate benchmarks using [rhash](https://archlinux.org/packages/?name=rhash) for the other supported hash algorithms, e.g. `rhash --benchmark --crc32c`.

## Partitionless Btrfs disk

> **Warning:** This type of setup is not ideal for a boot device and it is recommended to instead set up a Btrfs partition along with a separate [EFI system partition](../EFI_system_partition.md). Furthermore, GRUB strongly discourages installation to a partitionless disk.

Btrfs can occupy an entire data storage device, replacing the [MBR](../Partitioning.md#master-boot-record) or [GPT](../Partitioning.md#guid-partition-table) partitioning schemes, using [subvolumes](configuring-the-file-system.md#subvolumes) to simulate partitions. However, using a partitionless setup is not required to simply [create a Btrfs file system](file-system-creation.md) on an existing [partition](../Partitioning.md) that was created using another method. There are some limitations to partitionless single disk setups:

- Cannot place other [file systems](../File_systems.md) on another partition on the same disk.
- Due to the previous point, having an [ESP](../EFI_system_partition.md) on this disk is not possible. Another device is necessary for [UEFI](../Unified_Extensible_Firmware_Interface.md) boot.

To create a partitionless Btrfs disk, run the following command:

```
# mkfs.btrfs /dev/sdX
```

For example, use `/dev/sda` rather than `/dev/sda1`. The latter would format an existing partition instead of replacing the entire partitioning scheme. Because the root partition is Btrfs, make sure `btrfs` is compiled into the kernel, or put `btrfs` into [mkinitcpio.conf#MODULES](../Mkinitcpio.md#modules) and [regenerate the initramfs](../Mkinitcpio.md#image-creation-and-activation).

Install the [boot loader](../Arch_boot_process.md#boot-loader) like you would for a data storage device with a [Master Boot Record](../Partitioning.md#master-boot-record). See [Syslinux#Manually](../Syslinux.md#manually) or [GRUB/Tips and tricks#Install to partition or partitionless disk](../GRUB/Tips_and_tricks.md#install-to-partition-or-partitionless-disk). If your kernel does not boot due to `Failed to mount /sysroot.`, please add `GRUB_PRELOAD_MODULES="btrfs"` in `/etc/default/grub` and [generate](../GRUB/configuration.md#generate-the-main-configuration-file) the grub configuration.

## Conversion

> **Warning:** There are many reports on the btrfs mailing list about incomplete/corrupt/broken conversions. Make sure you have *working* backups of any data you cannot afford to lose. See the [Convert](https://btrfs.readthedocs.io/en/latest/Convert.html) page on the Btrfs wiki for more information.

> **Note:** Converting an existing filesystem to Btrfs is a time consuming operation. For a 4 TiB file system and a regular HDD, it can take up to 10 hours.

### Ext3/4 to Btrfs conversion

Boot from an install CD, then convert by doing:

```
# btrfs-convert /dev/partition
```

Mount the partition and test the conversion by checking the files. Be sure to change the `/etc/fstab` to reflect the change (*type* to `btrfs` and *fs_passno* −the last field− to `0` as Btrfs does not do a file system check on boot[\[19\]](https://btrfs.readthedocs.io/en/latest/fsck.btrfs.html#description:~:text=Traditional%20filesystems%20need%20to%20run%20their%20respective%20fsck%20utility%20in%20case%20the%20filesystem%20was%20not%20unmounted%20cleanly%20and%20the%20log%20needs%20to%20be%20replayed%20before%20mount.%20This%20is%20not%20needed%20for%20BTRFS.%20You%20should%20set%20fs_passno%20to%200.)). Also note that the UUID of the partition will have changed, so update fstab accordingly when using UUIDs. `chroot` into the system and rebuild your boot loader's menu list (see [Install from existing Linux](https://wiki.archlinux.org/title/Install_Arch_Linux_from_existing_Linux)). If converting a root file system, while still chrooted, [regenerate the initramfs](../Mkinitcpio.md#image-creation-and-activation) or the system will not successfully boot.

> **Note:**
> - If there is anything wrong, either unable to mount or write files to the newly converted Btrfs; there is always the option to rollback as long as the backup subvolume `/ext2_saved` is still there. Use the `btrfs-convert -r /dev/partition` command to rollback; this will discard any modifications to the newly converted Btrfs file system.
> - If mounting a converted ext partition results in an error like `ERROR: dev extent devid 1 physical offset XXX len XXX is beyond device boundary XXX`, the conversion might succeed if you create some empty space after the partition first. Rollback the conversion, then use `resize2fs` to shrink the partition by 50000 blocks and then grow it by 5000 blocks (creating 45000 free blocks). Then try the conversion again. See [upstream bug report](https://bugzilla.kernel.org/show_bug.cgi?id=206995).

After confirming that there are no problems, complete the conversion by deleting the backup `ext2_saved` sub-volume. Note that you cannot revert back to ext3/4 without it.

```
# btrfs subvolume delete /ext2_saved
```

Remember that some applications which were installed prior have to be adapted to Btrfs.

### NTFS to Btrfs conversion

NTFS can be converted using [ntfs2btrfs](https://aur.archlinux.org/packages/ntfs2btrfs/) (AUR) or [ntfs2btrfs-git](https://aur.archlinux.org/packages/ntfs2btrfs-git/) (AUR).

Unmount the target filesystem and run the conversion, the exact compression and checksum types can be specified:

```
# ntfs2btrfs -c zstd -h crc32c /dev/partition
```

If everything works well after the conversion, you can delete the `image/ntfs.img` image otherwise used for restoring the original filesystem.

### After conversion

> **Warning:** Only ever take these steps after confirming you're not going to revert to the original filesystem, as they make doing so impossible, even if you kept the recovery files.

There are some steps you can take after converting an existing filesystem into Btrfs.

Make file data more contiguous

```
# btrfs filesystem defrag -v -r -f -t 32M /mnt/filesystem
```

[#Balance](usage.md#balance) to make Btrfs metadata more compact

## Corruption recovery

> **Warning:** The tool `btrfs check` has known issues, see section [#btrfs check](troubleshooting.md#btrfs-check)

*btrfs-check* cannot be used on a mounted file system. To be able to use *btrfs-check* without booting from a live USB, add it to the initial ramdisk:

`/etc/mkinitcpio.conf`
```
BINARIES=(btrfs)
```

[Regenerate the initramfs](../Mkinitcpio.md#image-creation-and-activation).

Then if there is a problem booting, the utility is available for repair.

> **Note:** If the fsck process has to invalidate the space cache (and/or other caches?), it is normal for a subsequent boot to hang up for a while (it may give console messages about btrfs-transaction being hung). The system should recover from this after a while.

See [btrfs-check(8)](https://man.archlinux.org/man/btrfs-check.8) for more information.

## Booting into snapshots

In order to boot into a snapshot, the same procedure applies as for mounting a subvolume as your root partition, as given in section [mounting a subvolume as your root partition](configuring-the-file-system.md#mounting-subvolume-as-root), because snapshots can be mounted like subvolumes.

- If using [GRUB](../GRUB.md), you can automatically populate your boot menu with Btrfs snapshots when regenerating the configuration file with the help of [grub-btrfs](https://archlinux.org/packages/?name=grub-btrfs) or [grub-btrfs-git](https://aur.archlinux.org/packages/grub-btrfs-git/) (AUR).
- If using [rEFInd](../REFInd.md), you can automatically populate your boot menu with Btrfs snapshots with the help of [refind-btrfs](https://aur.archlinux.org/packages/refind-btrfs/) (AUR), after [enabling](../Help/Reading.md#control-of-systemd-units) `refind-btrfs.service`.
- If using [Limine](../Limine.md), you can install [limine-snapper-sync](https://aur.archlinux.org/packages/limine-snapper-sync/) (AUR), which automatically generates snapshot entries in your boot menu whenever your [Snapper](../Snapper.md) list changes after enabling `limine-snapper-sync.service`. See [Limine#Snapper snapshot integration for Btrfs](../Limine.md#snapper-snapshot-integration-for-btrfs) for more information.

## Use Btrfs subvolumes with systemd-nspawn

See the [systemd-nspawn#Use Btrfs subvolume as container root](../Systemd-nspawn.md#use-btrfs-subvolume-as-container-root) and [systemd-nspawn#Use temporary Btrfs snapshot of container](../Systemd-nspawn.md#use-temporary-btrfs-snapshot-of-container) articles.

## Reducing access time metadata updates

Because of the copy-on-write nature of Btrfs, simply accessing files can trigger the metadata copy and writing. Reducing the frequency of access time updates may eliminate this unexpected disk usage and increase performance. See [fstab#atime options](../Fstab.md#atime-options) for the available options.

## Incremental backup to external drive

The following packages use `btrfs send` and `btrfs receive` to send backups incrementally to an external drive. Refer to their documentation to see differences in implementation, features, and requirements.

- **snbk** — A command-line tool provided by [snapper](https://archlinux.org/packages/?name=snapper) for copying snapper snapshots to remote or local backups.
  <http://snapper.io/> || [snapper](https://archlinux.org/packages/?name=snapper)

- **btrbk** — Tool for creating snapshots and remote backups of Btrfs subvolumes.
  <https://github.com/digint/btrbk> || [btrbk](https://archlinux.org/packages/?name=btrbk)

- **snap-sync** — Use [Snapper](../Snapper.md) snapshots to backup to external drive or remote machine.
  <https://github.com/wesbarnett/snap-sync> || [snap-sync](https://aur.archlinux.org/packages/snap-sync/) (AUR)

The following package allows backing up snapper snapshots to non-Btrfs file systems:

- **snapborg** — borgmatic-like tool which integrates snapper snapshots with [borg](https://archlinux.org/packages/?name=borg) backups.
  <https://github.com/enzingerm/snapborg> || [snapborg](https://aur.archlinux.org/packages/snapborg/) (AUR)

## Automatic snapshots

For the managing and automatic creation of Btrfs snapshot, one may use a snapshot manager such as [Snapper](../Snapper.md), [Timeshift](../Timeshift.md) or [Yabsnap](../Yabsnap.md).

## Automatic notifications

Desktop notifications help you notice serious Btrfs issues immediately, offering better awareness compared to having no notifications at all.

[btrfs-desktop-notification](https://aur.archlinux.org/packages/btrfs-desktop-notification/) (AUR) provides desktop notifications for the following events:

- Booting into any read-only snapshot or system.
- Btrfs warning, error, or fatal messages appearing in the dmesg log.

See <https://gitlab.com/Zesko/btrfs-desktop-notification> for more information and configuration.

For proactive monitoring of the allocator state described in [#Displaying used/free space](usage.md#displaying-usedfree-space), install the [btrfs-headroom](https://aur.archlinux.org/packages/btrfs-headroom/) (AUR) package. It performs read-only periodic checks of raw allocator and metadata headroom and can report elevated risk of allocator-related `ENOSPC`, including conditions not apparent from [df(1)](https://man.archlinux.org/man/df.1). To run periodic checks, [enable](../Help/Reading.md#control-of-systemd-units) `btrfs-headroom.timer`. For desktop notifications, install the [jq](https://archlinux.org/packages/?name=jq) and [libnotify](https://archlinux.org/packages/?name=libnotify) packages and [enable](../Help/Reading.md#control-of-systemd-units) the `btrfs-headroom-notify.path` user unit.

## space cache v1 is being deprecated

If your Btrfs filesystem was created with older defaults, you may see a warning similar to this in your system logs:

```
BTRFS warning (device sdb4): space cache v1 is being deprecated and will be removed in a future release, please use -o space_cache=v2
```

To convert the Btrfs space cache from the older v1 format to the newer v2 format and resolve this warning, you can either modify the mount options for the partition to include `space_cache=v2` in [fstab](../Fstab.md), or perform the conversion manually:

```
# umount /dev/partition
# mount /dev/partition -o rw,space_cache=v2 /mnt
# umount /mnt
```

The result of the conversion can be inspected in the [systemd journal](../Systemd/Journal.md) log, e.g.

```
kernel: BTRFS info (device ...): creating free space tree
kernel: BTRFS info (device ...): setting compat-ro feature flag for FREE_SPACE_TREE (0x1)
kernel: BTRFS info (device ...): setting compat-ro feature flag for FREE_SPACE_TREE_VALID (0x2)
kernel: BTRFS info (device ...): cleaning free space cache v1
kernel: BTRFS info (device ...): enabling free space tree
```

> **Note:** After this conversion, Btrfs sets a compat-ro feature flag on the filesystem. As a result, this filesystem may no longer be able to be mounted by very old Btrfs kernel implementations.
