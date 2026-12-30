---
title: "File systems"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/File_systems"
license: "GFDL-1.3-or-later"
aliases: ["File Systems", "File system", "Filesystem"]
categories: ["File systems", "Lists"]
revision: 884914
updated: "2026-09-07"
---

# File systems

**Related articles**

- [Device file#lsblk](Device_file.md#lsblk)
- [File permissions and attributes](File_permissions_and_attributes.md)
- [fsck](Fsck.md)
- [fstab](Fstab.md)
- [List of applications/Utilities#Disks](List_of_applications/Utilities/disks.md)
- [Partitioning](Partitioning.md)
- [QEMU#Mounting a partition from a raw image](QEMU/communication-between-host-and-guest.md#mounting-a-partition-from-a-raw-image)
- [udev](Udev.md)
- [udisks](Udisks.md)
- [umask](Umask.md)
- [USB storage devices](USB_storage_devices.md)

From [Wikipedia](https://en.wikipedia.org/wiki/File_system):

In computing, a file system or filesystem controls how data is stored and retrieved. Without a file system, information placed in a storage medium would be one large body of data with no way to tell where one piece of information stops and the next begins. By separating the data into pieces and giving each piece a name, the information is easily isolated and identified. Taking its name from the way paper-based information systems are named, each group of data is called a "file". The structure and logic rules used to manage the groups of information and their names is called a "file system".

Individual drive partitions can be set up using one of the many different available file systems. Each has its own advantages, disadvantages, and unique idiosyncrasies. A brief overview of supported file systems follows; the links are to Wikipedia pages that provide much more information.

## Types of file systems

See [filesystems(5)](https://man.archlinux.org/man/filesystems.5) for a general overview and [Wikipedia:Comparison of file systems](https://en.wikipedia.org/wiki/Comparison_of_file_systems) for a detailed feature comparison. File systems already loaded by the kernel or built-in are listed in `/proc/filesystems`, while all the installed modules can be seen with `ls /lib/modules/$(uname -r)/kernel/fs`.

**In-tree and FUSE file systems**

| File system | Creation command | Userspace utilities | [Archiso](https://wiki.archlinux.org/title/Archiso) [\[1\]](https://gitlab.archlinux.org/archlinux/archiso/-/blob/master/configs/releng/packages.x86_64) | Kernel documentation [\[2\]](https://docs.kernel.org/filesystems/index.html) | Notes |
|---|---|---|---|---|---|
| [Btrfs](Btrfs.md) | [mkfs.btrfs(8)](https://man.archlinux.org/man/mkfs.btrfs.8) | [btrfs-progs](https://archlinux.org/packages/?name=btrfs-progs) | Yes | [btrfs.html](https://docs.kernel.org/filesystems/btrfs.html) | [Stability status](https://btrfs.readthedocs.io/en/latest/Status.html) |
| [VFAT](FAT.md) | [mkfs.fat(8)](https://man.archlinux.org/man/mkfs.fat.8) | [dosfstools](https://archlinux.org/packages/?name=dosfstools) | Yes | [vfat.html](https://docs.kernel.org/filesystems/vfat.html) | [Windows 9x](https://en.wikipedia.org/wiki/Windows_9x) file system. Commonly used for the [EFI system partition](EFI_system_partition.md), USB flash drives and SD cards. |
| [exFAT](https://en.wikipedia.org/wiki/exFAT) | [mkfs.exfat(8)](https://man.archlinux.org/man/mkfs.exfat.8) | [exfatprogs](https://archlinux.org/packages/?name=exfatprogs) | Yes |  | Commonly used for USB flash drives and SD cards. |
| [exFAT](https://en.wikipedia.org/wiki/exFAT) | [mkexfatfs(8)](https://man.archlinux.org/man/mkexfatfs.8) | [exfat-utils](https://archlinux.org/packages/?name=exfat-utils) | No | N/A (FUSE-based) |  |
| [F2FS](F2FS.md) | [mkfs.f2fs(8)](https://man.archlinux.org/man/mkfs.f2fs.8) | [f2fs-tools](https://archlinux.org/packages/?name=f2fs-tools) | Yes | [f2fs.html](https://docs.kernel.org/filesystems/f2fs.html) | Flash-based devices. Cannot be shrunk. |
| [ext3](Ext3.md) | [mkfs.ext3(8)](https://man.archlinux.org/man/mkfs.ext3.8) | [e2fsprogs](https://archlinux.org/packages/?name=e2fsprogs) | Yes | [ext3.html](https://docs.kernel.org/filesystems/ext3.html) |  |
| [ext4](Ext4.md) | [mkfs.ext4(8)](https://man.archlinux.org/man/mkfs.ext4.8) | [e2fsprogs](https://archlinux.org/packages/?name=e2fsprogs) | Yes | [ext4.html](https://docs.kernel.org/admin-guide/ext4.html) |  |
| [HFS](https://en.wikipedia.org/wiki/Hierarchical_File_System_%28Apple%29) | [mkfs.hfsplus(8)](https://manpages.debian.org/unstable/hfsprogs/mkfs.hfsplus.8.en.html) | [hfsprogs](https://aur.archlinux.org/packages/hfsprogs/) (AUR) | No | [hfs.html](https://docs.kernel.org/filesystems/hfs.html) | [Classic Mac OS](https://en.wikipedia.org/wiki/Classic_Mac_OS) file system |
| [HFS+](https://en.wikipedia.org/wiki/HFS_Plus) | [mkfs.hfsplus(8)](https://manpages.debian.org/unstable/hfsprogs/mkfs.hfsplus.8.en.html) | [hfsprogs](https://aur.archlinux.org/packages/hfsprogs/) (AUR) | No | [hfsplus.html](https://docs.kernel.org/filesystems/hfsplus.html) | [macOS](https://en.wikipedia.org/wiki/macOS) (8–10.12) file system |
| [JFS](JFS.md) | [mkfs.jfs(8)](https://man.archlinux.org/man/mkfs.jfs.8) | [jfsutils](https://archlinux.org/packages/?name=jfsutils) | Yes | [jfs.html](https://docs.kernel.org/admin-guide/jfs.html) |  |
| [JFFS2](https://en.wikipedia.org/wiki/JFFS2) | [mkfs.jffs2(1)](https://man.archlinux.org/man/mkfs.jffs2.1) | [mtd-utils](https://archlinux.org/packages/?name=mtd-utils) | No |  |  |
| [NILFS2](NILFS2.md) | [mkfs.nilfs2(8)](https://man.archlinux.org/man/mkfs.nilfs2.8) | [nilfs-utils](https://archlinux.org/packages/?name=nilfs-utils) | Yes | [nilfs2.html](https://docs.kernel.org/filesystems/nilfs2.html) | Mostly intended for flash based devices. Does not support [xattrs](Extended_attributes.md) and [ACLs](Access_Control_Lists.md). |
| [NTFS](NTFS.md) |  |  | Yes | [ntfs3.html](https://docs.kernel.org/filesystems/ntfs3.html) | [Windows NT](https://en.wikipedia.org/wiki/Windows_NT) file system. [\[3\]](https://www.paragon-software.com/home/ntfs3-driver-faq/) |
| [NTFS](NTFS.md) | mkfs.ntfs(8) | [ntfsprogs-plus](https://aur.archlinux.org/packages/ntfsprogs-plus/) (AUR) | No | [ntfs.html](https://docs.kernel.org/filesystems/ntfs.html) | New driver, available since Linux 7.1. It is based on the old (mostly) read-only driver that was removed in Linux 6.9. |
| [NTFS](NTFS.md) | [mkfs.ntfs(8)](https://man.archlinux.org/man/mkfs.ntfs.8) | [ntfs-3g](https://archlinux.org/packages/?name=ntfs-3g) | Yes | N/A (FUSE-based) | FUSE driver with extended capabilities. |
| [UDF](https://en.wikipedia.org/wiki/Universal_Disk_Format) | [mkfs.udf(8)](https://man.archlinux.org/man/mkfs.udf.8) | [udftools](https://archlinux.org/packages/?name=udftools) | Yes | [udf.html](https://docs.kernel.org/filesystems/udf.html) | ISO/IEC 13346 file system for disc images and DVDs/Blu-rays. Write support is limited to UDF 2.01 and older. UDF 2.50 and 2.60 are supported as read-only. |
| [XFS](XFS.md) | [mkfs.xfs(8)](https://man.archlinux.org/man/mkfs.xfs.8) | [xfsprogs](https://archlinux.org/packages/?name=xfsprogs) | Yes | [xfs.html](https://docs.kernel.org/admin-guide/xfs.html)<br>[xfs-delayed-logging-design.html](https://docs.kernel.org/filesystems/xfs/xfs-delayed-logging-design.html)<br>[xfs-self-describing-metadata.html](https://docs.kernel.org/filesystems/xfs/xfs-self-describing-metadata.html) | [Cannot be shrunk](https://web.archive.org/web/20220902080136/https://xfs.org/index.php/XFS_FAQ#Q:_Is_there_a_way_to_make_a_XFS_filesystem_larger_or_smaller.3F) |

**Out-of-tree file systems**

| File system | Creation command | Kernel patchset | Userspace utilities | Notes |
|---|---|---|---|---|
| [Bcachefs](Bcachefs.md) | [bcachefs format](https://wiki.gentoo.org/wiki/Bcachefs#Creation) | [bcachefs-dkms](https://archlinux.org/packages/?name=bcachefs-dkms) | [bcachefs-tools](https://archlinux.org/packages/?name=bcachefs-tools) | Removed from the kernel on 6.18 |
| [APFS](https://en.wikipedia.org/wiki/Apple_File_System) | [mkapfs(8)](https://man.archlinux.org/man/mkapfs.8) | [linux-apfs-rw-dkms](https://archlinux.org/packages/?name=linux-apfs-rw-dkms) | [apfsprogs](https://archlinux.org/packages/?name=apfsprogs) | [macOS](https://en.wikipedia.org/wiki/macOS) (10.13 and newer) file system. Read-only, experimental write support. See also [apfs-fuse-git](https://aur.archlinux.org/packages/apfs-fuse-git/) (AUR) FUSE version. |
| [ReiserFS](https://en.wikipedia.org/wiki/ReiserFS) | [mkfs.reiserfs(8)](https://manpages.debian.org/unstable/reiserfsprogs/mkfs.reiserfs.8.en.html) |  | [reiserfsprogs](https://aur.archlinux.org/packages/reiserfsprogs/) (AUR) | Removed from the kernel on 6.13. |
| [Reiser4](https://en.wikipedia.org/wiki/Reiser4) | [mkfs.reiser4(8)](https://manpages.debian.org/unstable/reiser4progs/mkfs.reiser4.8.en.html) |  | [reiser4progs](https://aur.archlinux.org/packages/reiser4progs/) (AUR) |  |
| [ZFS](ZFS.md) |  | [zfs-linux](https://aur.archlinux.org/packages/zfs-linux/) (AUR), [zfs-dkms](https://aur.archlinux.org/packages/zfs-dkms/) (AUR) | [zfs-utils](https://aur.archlinux.org/packages/zfs-utils/) (AUR) | [OpenZFS](https://en.wikipedia.org/wiki/OpenZFS) port |

### Journaling

The ext3/4, HFS+, JFS, NTFS, ReiserFS, and XFS file systems use [journaling](https://en.wikipedia.org/wiki/Journaling_file_system). Journaling provides fault-resilience by logging changes before they are committed to the file system. In the event of a system crash or power failure, such file systems are faster to bring back online and less likely to become corrupted. The logging takes place in a dedicated area of the file system. The configurability of the journaling features varies for the file systems. ext3/4 has most flexibility - its journaling options can be enabled/disabled, HFS+ can be safely configured via macOS only, JFS and XFS require journaling, and with ReiserFS the journal writes to disk can be disabled (but not the journal itself).

ext3/4 offer data-mode journaling, which can optionally log data in addition to the metadata. Data-mode journaling comes with a speed penalty, because it does two write operations: first to the journal and then to the disk. Therefore, data-mode journaling is not enabled by default.

In the same vein, Reiser4 offers configurable ["transaction models"](https://reiser4.wiki.kernel.org/index.php/Reiser4_transaction_models): a special model called [wandering logs](https://reiser4.wiki.kernel.org/index.php/V4#Wandering_Logs), which eliminates the need to write to the disk twice; **write-anywhere**, a pure [copy-on-write](https://en.wikipedia.org/wiki/Copy-on-write#In_computer_storage) approach; and a combined approach called **hybrid** which heuristically alternates between the two.

File systems based on copy-on-write (also known as write-anywhere), such as Reiser4, Btrfs, Bcachefs and ZFS, by design operate on full atomicity and also provide checksums for both metadata and inline data (operations entirely occur, or they entirely do not, and in properly functioning hardware data does not corrupt due to operations half-occurring). Therefore, these file systems are by design much less prone to data loss than other file systems and have no need to use traditional journal to protect metadata, because they are never updated in-place. Although Btrfs still has a journal-like log tree, it is only used to speed-up fdatasync/fsync. Note Bcachefs and ZFS allow to change checksum features after file system creation, Btrfs and Reiser4 not.

FAT, exFAT, ext2, and HFS provide neither journaling nor atomicity, They are for temporary or legacy use and not recommended for use when reliable storage is needed.

### FUSE-based file systems

See [FUSE](FUSE.md).

### Stackable file systems

- **[eCryptfs](ECryptfs.md)** — The enterprise cryptographic file system is a package of disk encryption software for Linux. It is implemented as a POSIX-compliant file system–level encryption layer, aiming to offer functionality similar to that of GnuPG at the operating system level.
  <https://ecryptfs.org> || [ecryptfs-utils](https://archlinux.org/packages/?name=ecryptfs-utils)

- **mergerfs** — a FUSE based union file system.
  <https://github.com/trapexit/mergerfs> || [mergerfs](https://aur.archlinux.org/packages/mergerfs/) (AUR)

- **mhddfs** — Multi-HDD FUSE file system, a FUSE based union file system.
  <http://mhddfs.uvw.ru> || [mhddfs](https://aur.archlinux.org/packages/mhddfs/) (AUR)

- **[overlayfs](Overlay_filesystem.md)** — OverlayFS is a file system service for Linux which implements a union mount for other file systems.
  <https://docs.kernel.org/filesystems/overlayfs.html> || [linux](https://archlinux.org/packages/?name=linux)

- **unionfs-fuse** — A user space Unionfs implementation.
  <https://github.com/rpodgorny/unionfs-fuse> || [unionfs-fuse](https://aur.archlinux.org/packages/unionfs-fuse/) (AUR)

### Read-only file systems

- **DwarFS** — DwarFS is a fast high compression read-only file system for Linux and Windows. DwarFS more or less supports the same features as SquashFS, but is able to compress better, and has configurable hash algorithm.
  <https://github.com/mhx/dwarfs> || [dwarfs](https://aur.archlinux.org/packages/dwarfs/) (AUR)

- **[EROFS](https://en.wikipedia.org/wiki/EROFS)** — Enhanced Read-Only File System is a lightweight read-only file system, it aims to improve performance and compress storage capacity.
  <https://erofs.docs.kernel.org/> || [erofs-utils](https://archlinux.org/packages/?name=erofs-utils)

- **[SquashFS](https://en.wikipedia.org/wiki/SquashFS)** — SquashFS is a compressed read-only file system. SquashFS compresses files, inodes and directories, and supports block sizes up to 1 MiB for greater compression.
  <https://github.com/plougher/squashfs-tools> || [squashfs-tools](https://archlinux.org/packages/?name=squashfs-tools)

### Clustered file systems

- **[BeeGFS](BeeGFS.md)** — A parallel file system, developed and optimized for high-performance computing.
  <https://www.beegfs.io/c/> || [beegfs-client](https://aur.archlinux.org/packages/beegfs-client/) (AUR)

- **[Ceph](Ceph.md)** — Unified, distributed storage system designed for excellent performance, reliability and scalability.
  <https://ceph.com/> || [ceph](https://aur.archlinux.org/packages/ceph/) (AUR)

- **[Glusterfs](Glusterfs.md)** — Cluster file system capable of scaling to several peta-bytes.
  <https://www.gluster.org/> || [glusterfs](https://archlinux.org/packages/?name=glusterfs)

- **[IPFS](InterPlanetary_File_System.md)** — A peer-to-peer hypermedia protocol to make the web faster, safer, and more open. IPFS aims replace HTTP and build a better web for all of us. Uses blocks to store parts of a file, each network node stores only content it is interested, provides deduplication, distribution, scalable system limited only by users. (currently in alpha)
  <https://ipfs.io/> || [kubo](https://archlinux.org/packages/?name=kubo)

- **[MinIO](MinIO.md)** — MinIO offers high-performance, S3 compatible object storage.
  <https://min.io> || [minio](https://aur.archlinux.org/packages/minio/) (AUR)

- **[MooseFS](https://en.wikipedia.org/wiki/MooseFS)** — MooseFS is a fault tolerant, highly available and high performance scale-out network distributed file system.
  <https://moosefs.com> || [moosefs](https://archlinux.org/packages/?name=moosefs)

- **[OpenAFS](https://en.wikipedia.org/wiki/OpenAFS)** — Open source implementation of the AFS distributed file system
  <https://www.openafs.org> || [openafs](https://aur.archlinux.org/packages/openafs/) (AUR)

- **[OrangeFS](https://en.wikipedia.org/wiki/OrangeFS)** — OrangeFS is a scale-out network file system designed for transparently accessing multi-server-based disk storage, in parallel. Has optimized MPI-IO support for parallel and distributed applications. Simplifies the use of parallel storage not only for Linux clients, but also for Windows, Hadoop, and WebDAV. POSIX-compatible. Part of Linux kernel since version 4.6.
  <https://www.orangefs.org/> || not packaged? [search in AUR](https://aur.archlinux.org/packages/)

### Shared-disk file system

- **[GFS2](https://en.wikipedia.org/wiki/GFS2)** — GFS2 allows all members of a cluster to have direct concurrent access to the same shared block storage
  <https://pagure.io/gfs2-utils> || [gfs2-utils](https://aur.archlinux.org/packages/gfs2-utils/) (AUR)

- **[OCFS2](https://en.wikipedia.org/wiki/OCFS2)** — The Oracle Cluster File System (version 2) is a shared disk file system developed by Oracle Corporation and released under the GNU General Public License
  <https://oss.oracle.com/projects/ocfs2/> || [ocfs2-tools](https://aur.archlinux.org/packages/ocfs2-tools/) (AUR)

- **[VMware VMFS](https://en.wikipedia.org/wiki/VMware_VMFS)** — VMware's VMFS (Virtual Machine File System) is used by the company's flagship server virtualization suite, vSphere.
  <https://core.vmware.com/resource/vmware-vsphere-vmfs> || [vmfs-tools](https://aur.archlinux.org/packages/vmfs-tools/) (AUR)

## Identify existing file systems

To identify existing file systems, you can use [lsblk](Device_file.md#lsblk):

`$ lsblk -f`
```
NAME   FSTYPE LABEL     UUID                                 MOUNTPOINT
sdb
└─sdb1 vfat   Transcend 4A3C-A9E9
```

An existing file system, if present, will be shown in the `FSTYPE` column. If [mounted](File_systems.md#mount-a-file-system), it will appear in the `MOUNTPOINT` column.

## Create a file system

File systems are usually created on a [partition](Partitioning.md), inside logical containers such as [LVM](LVM.md), [RAID](RAID.md) and [dm-crypt](Dm-crypt.md), or on a regular file (see [Wikipedia:Loop device](https://en.wikipedia.org/wiki/Loop_device)). This section describes the partition case.

> **Note:** File systems can be written directly to a disk, known as a *superfloppy* or [partitionless disk](Partitioning.md#partitionless-disk). Certain limitations are involved with this method, particularly if [booting](Arch_boot_process.md) from such a drive. See [Btrfs#Partitionless Btrfs disk](Btrfs/tips-and-tricks.md#partitionless-btrfs-disk) for an example.

> **Warning:**
> - After creating a new file system, data previously stored on this partition can unlikely be recovered. **Create a backup of any data you want to keep**.
> - The purpose of a given partition may restrict the choice of file system. For example, an [EFI system partition](EFI_system_partition.md) must contain a [FAT32](FAT.md) file system, and the file system containing the `/boot` directory must be supported by the [boot loader](Arch_boot_process.md#boot-loader).

Before continuing, [identify the device](Device_file.md#lsblk) where the file system will be created and whether or not it is mounted. For example:

`$ lsblk -f`
```
NAME   FSTYPE   LABEL       UUID                                 MOUNTPOINT
sda
├─sda1                      C4DA-2C4D
├─sda2 ext4                 5b1564b2-2e2c-452c-bcfa-d1f572ae99f2 /mnt
└─sda3                      56adc99b-a61e-46af-aab7-a6d07e504652
```

Mounted file systems **must** be [unmounted](File_systems.md#unmount-a-file-system) before proceeding. In the above example an existing file system is on `/dev/sda2` and is mounted at `/mnt`. It would be unmounted with:

```
# umount /dev/sda2
```

To find just mounted file systems, see [#List mounted file systems](File_systems.md#list-mounted-file-systems).

To create a new file system, use [mkfs(8)](https://man.archlinux.org/man/mkfs.8). See [#Types of file systems](File_systems.md#types-of-file-systems) for the exact type, as well as userspace utilities you may wish to install for a particular file system.

For example, to create a new file system of type [ext4](Ext4.md) (common for Linux data partitions) on `/dev/sda1`, run:

```
# mkfs.ext4 /dev/sda1
```

> **Tip:**
> - Use the `-L` flag of *mkfs.ext4* to specify a [file system label](Persistent_block_device_naming.md#by-label). *e2label* can be used to change the label on an existing file system.
> - File systems may be *resized* after creation, with certain limitations. For example, an [XFS](XFS.md) file system's size can be increased, but not reduced. See [Wikipedia:Comparison of file systems#Resize capabilities](https://en.wikipedia.org/wiki/Comparison_of_file_systems#Resize_capabilities) and the respective file system documentation for details.

The new file system can now be mounted to a directory of choice.

## Mount a file system

To manually mount a file system located on a device (e.g., a partition) to a directory, use [mount(8)](https://man.archlinux.org/man/mount.8). This example mounts `/dev/sda1` to `/mnt`.

```
# mount /dev/sda1 /mnt
```

This attaches the file system on `/dev/sda1` at the directory `/mnt`, making the contents of the file system visible. Any data that existed at `/mnt` before this action is made invisible until the device is unmounted.

[fstab](Fstab.md) contains information on how devices should be automatically mounted if present. See the [fstab](Fstab.md) article for more information on how to modify this behavior.

If a device is specified in `/etc/fstab` and only the device or mount point is given on the command line, that information will be used in mounting. For example, if `/etc/fstab` contains a line indicating that `/dev/sda1` should be mounted to `/mnt`, then the following will automatically mount the device to that location:

```
# mount /dev/sda1
```

Or

```
# mount /mnt
```

*mount* contains several options, many of which depend on the file system specified. The options can be changed, either by:

- using flags on the command line with *mount*
- editing [fstab](Fstab.md)
- creating [udev](Udev.md) rules
- [compiling the kernel yourself](https://wiki.archlinux.org/title/Arch_build_system)
- or using file system–specific mount scripts (located at `/usr/bin/mount.*`).

See these related articles and the article of the file system of interest for more information.

> **Tip:**
> - File systems can also be mounted with *systemd-mount* instead of *mount*. If the mount point is not specified, the file system will be mounted at `/run/media/system/device_identifier/`. This allows to easily mount a file system without having to decide where to mount it. See [systemd-mount(1)](https://man.archlinux.org/man/systemd-mount.1) for usage and more details.
> - To mount file systems as an ordinary user, see [udisks#Usage](Udisks.md#usage). This also allows mounting without having root permissions, a full graphical environment or a file manager which utilizes udisks.

### List mounted file systems

To list all mounted file systems, use [findmnt(8)](https://man.archlinux.org/man/findmnt.8):

```
$ findmnt
```

*findmnt* takes a variety of arguments which can filter the output and show additional information. For example, it can take a device or mount point as an argument to show only information on what is specified:

```
$ findmnt /dev/sda1
```

*findmnt* gathers information from `/etc/fstab`, `/etc/mtab`, and `/proc/self/mounts`.

### Unmount a file system

To unmount a file system use [umount(8)](https://man.archlinux.org/man/umount.8). Either the device containing the file system (e.g., `/dev/sda1`) or the mount point (e.g., `/mnt`) can be specified:

```
# umount /dev/sda1
```

or

```
# umount /mnt
```

## Troubleshooting

### "linux Structure needs cleaning"

[Unmount](File_systems.md#unmount-a-file-system) the file system and run [fsck](Fsck.md) on the problematic volume.

## See also

- [filesystems(5)](https://man.archlinux.org/man/filesystems.5)
- [systemd-mount(1)](https://man.archlinux.org/man/systemd-mount.1)
- [Documentation of file systems supported by Linux](https://docs.kernel.org/filesystems/index.html)
- [Wikipedia:File systems](https://en.wikipedia.org/wiki/File_systems)
- [Wikipedia:Mount (Unix)](https://en.wikipedia.org/wiki/Mount_%28Unix%29)
