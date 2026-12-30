---
title: "Filesystems in the Linux kernel"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/filesystems/index.html"
license: "GPL-2.0-only"
---

# Filesystems in the Linux kernel

This under-development manual will, some glorious day, provide comprehensive information on how the Linux virtual filesystem (VFS) layer works, along with the filesystems that sit below it. For now, what we have can be found below.

## Core VFS documentation

See these manuals for documentation about the VFS layer itself and how its algorithms work.

- [Overview of the Linux Virtual File System](vfs.md)
- [Pathname lookup](path-lookup.md)
- [Linux Filesystems API summary](api-summary.md)
- [splice and pipes](splice.md)
- [Locking](locking.md)
- [Directory Locking](directory-locking.md)
- [The Devpts Filesystem](devpts.md)
- [Linux Directory Notification](dnotify.md)
- [Fiemap Ioctl](fiemap.md)
- [File management in the Linux kernel](files.md)
- [File Locking Release Notes](locks.md)
- [Multigrain Timestamps](multigrain-ts.md)
- [Filesystem Mount API](mount_api.md)
- [Quota subsystem](quota.md)
- [The seq_file Interface](seq_file.md)
- [Shared Subtrees](sharedsubtree.md)
- [Idmappings](idmappings.md)
- [VFS iomap Documentation](iomap/index.md)
- [Automount Support](automount-support.md)
- [Filesystem Caching](caching/index.md)
- [Changes since 2.5.0:](porting.md)

## Filesystem support layers

Documentation for the support code within the filesystem layer for use in filesystem implementations.

- [Buffer Heads](buffer.md)
- [The Linux Journalling API](journalling.md)
- [Filesystem-level encryption (fscrypt)](fscrypt.md)
- [fs-verity: read-only file-based authenticity protection](fsverity.md)
- [Network Filesystem Services Library](netfs_library.md)

## Filesystems

Documentation for filesystem implementations.

- [v9fs: Plan 9 Resource Sharing for Linux](9p.md)
- [Acorn Disc Filing System - ADFS](adfs.md)
- [Overview of Amiga Filesystems](affs.md)
- [kAFS: AFS FILESYSTEM](afs.md)
- [autofs - how it works](autofs.md)
- [Miscellaneous Device control operations for the autofs kernel module](autofs-mount-control.md)
- [BeOS filesystem for Linux](befs.md)
- [BFS Filesystem for Linux](bfs.md)
- [BTRFS](btrfs.md)
- [Ceph Distributed File System](ceph.md)
- [Coda Kernel-Venus Interface](coda.md)
- [Configfs - Userspace-driven Kernel Object Configuration](configfs.md)
- [Cramfs - cram a filesystem onto a small ROM](cramfs.md)
- [Direct Access for files](dax.md)
- [DebugFS](debugfs.md)
- [DLMFS](dlmfs.md)
- [eCryptfs: A stacked cryptographic filesystem for Linux](ecryptfs.md)
- [efivarfs - a (U)EFI variable filesystem](efivarfs.md)
- [EROFS - Enhanced Read-Only File System](erofs.md)
- [The Second Extended Filesystem](ext2.md)
- [Ext3 Filesystem](ext3.md)
- [ext4 Data Structures and Algorithms](ext4/index.md)
- [Flash-Friendly File System (F2FS)](f2fs.md)
- [Global File System 2](gfs2.md)
- [uevents and GFS2](gfs2-uevents.md)
- [Glock internal locking rules](gfs2-glocks.md)
- [Macintosh HFS Filesystem for Linux](hfs.md)
- [Macintosh HFSPlus Filesystem for Linux](hfsplus.md)
- [Read/Write HPFS 2.09](hpfs.md)
- [FUSE (Filesystem in Userspace) Technical Documentation](fuse/index.md)
- [Inotify - A Powerful yet Simple File Change Notification System](inotify.md)
- [ISO9660 Filesystem](isofs.md)
- [NILFS2](nilfs2.md)
- [NFS](nfs/index.md)
- [NTFS3](ntfs3.md)
- [OCFS2 filesystem](ocfs2.md)
- [OCFS2 file system - online file check](ocfs2-online-filecheck.md)
- [Optimized MPEG Filesystem (OMFS)](omfs.md)
- [ORANGEFS](orangefs.md)
- [Overlay Filesystem](overlayfs.md)
- [The /proc Filesystem](proc.md)
- [The QNX6 Filesystem](qnx6.md)
- [Ramfs, rootfs and initramfs](ramfs-rootfs-initramfs.md)
- [relay interface (formerly relayfs)](relay.md)
- [User Interface for Resource Control feature (resctrl)](resctrl.md)
- [ROMFS - ROM File System](romfs.md)
- [CIFS](smb/index.md)
- [SPU Filesystem](spufs/index.md)
- [Squashfs 4.0 Filesystem](squashfs.md)
- [sysfs - \_The\_ filesystem for exporting kernel objects](sysfs.md)
- [Tmpfs](tmpfs.md)
- [UBI File System](ubifs.md)
- [UBIFS Authentication Support](ubifs-authentication.md)
- [UDF file system](udf.md)
- [virtiofs: virtio-fs host\<->guest shared file system](virtiofs.md)
- [VFAT](vfat.md)
- [XFS Filesystem Documentation](xfs/index.md)
- [ZoneFS - Zone filesystem for Zoned block devices](zonefs.md)
