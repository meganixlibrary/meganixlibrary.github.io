---
title: "ZFS"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/ZFS"
license: "GFDL-1.3-or-later"
categories: ["File systems", "Oracle"]
revision: 884341
updated: "2026-09-04"
---

# ZFS

**Related articles**

- [/Virtual disks](ZFS/Virtual_disks.md)
- [File systems](File_systems.md)
- [Install Arch Linux on ZFS](https://wiki.archlinux.org/title/Install_Arch_Linux_on_ZFS)

[ZFS](https://en.wikipedia.org/wiki/ZFS)—previously Zettabyte File System—features:

- [logical volume management](https://en.wikipedia.org/wiki/Logical_volume_management) (pooled storage) with [checkpoints](https://openzfs.github.io/openzfs-docs/man/master/7/zpoolconcepts.7.html#Pool_checkpoint),
- [copy-on-write](https://en.wikipedia.org/wiki/Copy-on-write),
- [snapshots](https://en.wikipedia.org/wiki/Snapshot_%28computer_storage%29), [clones](https://openzfs.github.io/openzfs-docs/man/master/7/zfsconcepts.7.html#Clones) (writable snapshots) and [bookmarks](https://openzfs.github.io/openzfs-docs/man/master/7/zfsconcepts.7.html#Bookmarks) (lightweight change markers),
- [scrubbing](https://openzfs.github.io/openzfs-docs/man/master/8/zpool-scrub.8.html) (data integrity verification and automatic repair),
- [RAID-Z](https://en.wikipedia.org/wiki/RAID-Z),
- a maximum 16 [exabyte](https://en.wikipedia.org/wiki/Exabyte) file size,
- a maximum 256 quadrillion [zettabyte](https://en.wikipedia.org/wiki/Zettabyte) storage with no limit on number of filesystems (datasets) or files.

For an overview of ZFS concepts see [zfsconcepts(7)](https://openzfs.github.io/openzfs-docs/man/master/7/zfsconcepts.7.html).

For an overview of ZFS storage pools see [zpoolconcepts(7)](https://openzfs.github.io/openzfs-docs/man/master/7/zpoolconcepts.7.html), see also [zpool(8)](https://openzfs.github.io/openzfs-docs/man/master/8/zpool.8.html).

ZFS is licensed under the [Common Development and Distribution License](https://en.wikipedia.org/wiki/Common_Development_and_Distribution_License) (CDDL). Because the CDDL is incompatible with the [GNU General Public License](https://en.wikipedia.org/wiki/GNU_General_Public_License) (GPL), [it is not possible](https://sfconservancy.org/blog/2016/feb/25/zfs-and-linux/) for ZFS to be included in the [Linux kernel](Kernel.md). This requirement, however, does not prevent a native Linux kernel module from being developed and distributed by a third party, as is the case with [OpenZFS](https://en.wikipedia.org/wiki/OpenZFS) (previously named [ZFS on Linux](https://en.wikipedia.org/wiki/ZFS_on_Linux)).

As a result of ZFS not being included in the Linux kernel (with other words, ZFS kernel modules are [out-of-tree](https://docs.kernel.org/kbuild/modules.html#introduction)), and Arch Linux is a [rolling release](https://en.wikipedia.org/wiki/Rolling_release) distribution:

- OpenZFS project must keep up with Linux kernel versions.
- After making stable OpenZFS release—[ArchZFS](https://github.com/archzfs/archzfs/wiki) maintainers release them.
- There will often be brief periods when the kernel-specific packages in the [ArchZFS](https://wiki.archlinux.org/title/Unofficial_user_repositories#ArchZFS) repository are not in sync with those in the Arch Linux repositories. This situation locks down the normal rolling update process by unsatisfied dependencies because the new kernel version, proposed by update, is unsupported by ArchZFS.
- So you might prefer to use the Dynamic Kernel Module Support (DKMS) [package](ZFS/installation.md#dkms), but ZFS modules may fail to compile with the latest kernel if it is unsupported by OpenZFS.

## Parts of this page

- [Installation](ZFS/installation.md)
- [systemd configuration](ZFS/systemd-configuration.md)
- [Usage examples](ZFS/usage-examples.md)
- [Storage pools](ZFS/storage-pools.md)
- [Datasets](ZFS/datasets.md)
- [Tuning](ZFS/tuning.md)
- [Tips and tricks](ZFS/tips-and-tricks.md)
- [Troubleshooting](ZFS/troubleshooting.md)
- [See also](ZFS/see-also.md)
