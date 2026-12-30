---
title: "NTFS"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/NTFS"
license: "GFDL-1.3-or-later"
aliases: ["NTFS3"]
categories: ["File systems"]
revision: 884083
updated: "2026-08-31"
---

# NTFS

**Related articles**

- [File systems](File_systems.md)
- [NTFS-3G](NTFS-3G.md)

From [Wikipedia](https://en.wikipedia.org/wiki/NTFS):

**NTFS (New Technology File System)** is a proprietary journaling file system developed by Microsoft. Starting with Windows NT 3.1, it is the default file system of the Windows NT family.

Linux has two kernel drivers for NTFS with both read and write support:

- [ntfs3](https://docs.kernel.org/filesystems/ntfs3.html)—originally upstreamed to the Linux kernel by [Paragon](https://www.phoronix.com/news/Paragon-Read-Write-NTFS-Linux). There are no userspace utilities alongside the ntfs3 kernel driver. To format partitions and perform maintenance, you can [install](Help/Reading.md#installation-of-packages) the [ntfsprogs](https://archlinux.org/packages/?name=ntfsprogs) package from [NTFS-3G](NTFS-3G.md) or use a Windows machine.
- [ntfs](https://docs.kernel.org/filesystems/ntfs.html)—available since Linux 7.1 and based on the old (mostly) read-only driver that was removed in Linux 6.9. Userspace utilities are available in [ntfsprogs-plus](https://aur.archlinux.org/packages/ntfsprogs-plus/) (AUR).

There is no objectively better driver at the moment, both have pros and cons along with some other subtle differences in operation. Notably:

- *ntfs* is supposed to have slightly better performance overall.
- Differences in [TRIM](Solid_state_drive.md#trim) implementation.

## Tips and tricks

### Prevent creation of names not allowed by Windows

NTFS itself does not have restrictions for characters and names used, but [Windows does](https://learn.microsoft.com/en-us/windows/win32/fileio/naming-a-file#naming-conventions).

The kernel drivers support `windows_names` [mount(8)](https://man.archlinux.org/man/mount.8) option. Use it to strictly maintain compatibility.

### Use the ntfs driver in GUI file managers

Most GUI file managers use [udisks](Udisks.md) to mount, it prefers the *ntfs3* driver by default. To use the *ntfs* driver instead, see [udisks#Set preferred drivers](Udisks.md#set-preferred-drivers).

## Known issues

### Explicit file system type required to mount

On kernels before 7.1, by default NTFS partitions may mount read-only or fail to mount completely.

In such case you need to explicitly specify the file system type as `ntfs3`. For example, using [mount(8)](https://man.archlinux.org/man/mount.8)'s `-t`/`--types` option:

```
# mount -t ntfs3 /dev/sdxY /mnt
```

Or using [fstab](Fstab.md):

`/etc/fstab`
```
/dev/sdxY /mnt ntfs3 defaults 0 0
```

## Troubleshooting

### File system mounts read-only

If using a kernel older than 7.1, use `ntfs3` to mount the file system read-write. See [#Explicit file system type required to mount](NTFS.md#explicit-file-system-type-required-to-mount).

### unknown filesystem type 'ntfs'

When [mounting](File_systems.md#mount-a-file-system) NTFS, you can encounter an error such as:

```
mount: /mnt: unknown filesystem type 'ntfs'
```

See [#Explicit file system type required to mount](NTFS.md#explicit-file-system-type-required-to-mount).

### Unable to mount with ntfs3 with partition marked dirty

When trying to mount a good NTFS partition (i.e. which successfully mounts with NTFS-3G and for which `ntfsfix --no-action` does not report any error), you may get the following error:

```
mount: /mnt: wrong fs type, bad option, bad superblock on /dev/sdb1, missing codepage or helper program, or other error.
       dmesg(1) may have more information after failed mount system call.
```

ntfs3 will not mount a partition where the volume is marked dirty without the force option. `dmesg` explicitly helps recognizing the situation, saying:

```
sdb1: volume is dirty and "force" flag is not set!
```

You can try passing the `--clear-dirty` argument to [ntfsfix(8)](https://man.archlinux.org/man/ntfsfix.8) to clean it. [\[1\]](https://bbs.archlinux.org/viewtopic.php?id=271650)

## See also

- [NTFS3 kernel documentation](https://docs.kernel.org/filesystems/ntfs3.html)
- [NTFS3 Driver FAQ](https://www.paragon-software.com/home/ntfs3-driver-faq/) – Paragon Software Group
- [NTFS3 performance comparison](https://openbenchmarking.org/result/2009092-NE-NTFSCOMPA56)
