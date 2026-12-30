---
title: "ZFS: Installation"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/ZFS#Installation"
license: "GFDL-1.3-or-later"
categories: ["File systems", "Oracle"]
revision: 884341
updated: "2026-09-04"
part_of: "ZFS.md"
---

# ZFS: Installation

The kernel modules for ZFS can be installed in two ways—either installing a package that provides the modules for a specific kernel version or using a [Dynamic Kernel Module Support](../Dynamic_Kernel_Module_Support.md) (DKMS) package that builds the modules for installed kernels.

ZFS userspace utilities—such as [zfs(8)](https://openzfs.github.io/openzfs-docs/man/master/8/zfs.8.html) and [zpool(8)](https://openzfs.github.io/openzfs-docs/man/master/8/zpool.8.html)—are provided by the [zfs-utils](https://aur.archlinux.org/packages/zfs-utils/) (AUR) package which is a dependency of all ZFS kernel module packages.

For using ZFS on the [root partition](../Partitioning.md) see [Install Arch Linux on ZFS](https://wiki.archlinux.org/title/Install_Arch_Linux_on_ZFS).

## Kernel-specific packages

Install from the [ArchZFS](https://wiki.archlinux.org/title/Unofficial_user_repositories#ArchZFS) repository or alternatively the [Arch User Repository](https://wiki.archlinux.org/title/Arch_User_Repository):

- [zfs-linux](https://aur.archlinux.org/packages/zfs-linux/) (AUR) — for the [linux](https://archlinux.org/packages/?name=linux) kernel package,
- [zfs-linux-hardened](https://aur.archlinux.org/packages/zfs-linux-hardened/) (AUR) — for the [linux-hardened](https://archlinux.org/packages/?name=linux-hardened) kernel package,
- [zfs-linux-lts](https://aur.archlinux.org/packages/zfs-linux-lts/) (AUR) — for the [linux-lts](https://archlinux.org/packages/?name=linux-lts) kernel package,
- *zfs-linux-zen* — for the [linux-zen](https://archlinux.org/packages/?name=linux-zen) kernel package.

Test the installation by running `zpool status`. If an "insmod" error is produced, try `depmod -a`.

> **Tip:** You can [downgrade](https://wiki.archlinux.org/title/Downgrading_packages) your kernel version to the one which is supported by the [ArchZFS](https://wiki.archlinux.org/title/Unofficial_user_repositories#ArchZFS) repository if your current kernel is newer, or switch to the [longterm](../Kernel.md#officially-supported-kernels) kernel.

> **Note:** ZFS kernel modules are tied to a specific kernel version. It will not be possible to apply any kernel updates until updated packages are uploaded to AUR or the [ArchZFS](https://wiki.archlinux.org/title/Unofficial_user_repositories#ArchZFS) repository.

## DKMS

Users can make use of [Dynamic Kernel Module Support](../Dynamic_Kernel_Module_Support.md) (DKMS) to rebuild the ZFS modules automatically.

[Install](../Help/Reading.md#installation-of-packages) the [zfs-dkms](https://aur.archlinux.org/packages/zfs-dkms/) (AUR) package from the [ArchZFS](https://wiki.archlinux.org/title/Unofficial_user_repositories#ArchZFS) repository or alternatively the [Arch User Repository](https://wiki.archlinux.org/title/Arch_User_Repository).

To compile the ZFS modules provided by the aforementioned DKMS packages, it is also necessary to install the appropriate headers packages for your installed kernels—e.g. [linux-headers](https://archlinux.org/packages/?name=linux-headers) for [linux](https://archlinux.org/packages/?name=linux), [linux-lts-headers](https://archlinux.org/packages/?name=linux-lts-headers) for [linux-lts](https://archlinux.org/packages/?name=linux-lts), etc. When either the DKMS packages or the kernel is updated, the kernel modules will be automatically recompiled thanks to the DKMS [pacman hook](https://wiki.archlinux.org/title/Pacman#Hooks).

> **Tip:** You might want to add an `IgnorePkg` entry to the [pacman.conf](https://wiki.archlinux.org/title/Pacman#Configuration) file to prevent these packages from upgrading when doing a regular update.

> **Note:** Occasionally, the DKMS package might not compile against the newest kernel packages in Arch Linux. Using the [longterm](../Kernel.md#officially-supported-kernels) kernel may provide better compatibility with out-of-tree kernel modules.
