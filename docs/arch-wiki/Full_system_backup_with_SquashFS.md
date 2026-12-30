---
title: "Full system backup with SquashFS"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Full_system_backup_with_SquashFS"
license: "GFDL-1.3-or-later"
categories: ["Backup"]
revision: 832515
updated: "2025-04-23"
---

# Full system backup with SquashFS

**Related articles**

- [Full system backup with tar](Full_system_backup_with_tar.md)

Compressed backup archives of whole filesystems can be made in the [SquashFS](File_systems.md#read-only-file-systems) format. Backup and retrieval takes relatively less time with its random access capability, but any kind of modification other than appending is not yet possible.

| Device File | Description |
|---|---|
| /dev/sdB | Backup Drive |
| /dev/sdL | Live Medium |
| /dev/sdSRC | Drive to Be Backed Up |

## Pros and cons

Pros:

- No partitioning, no guessing how much size is required
- Should be supported by most rescue disks running at least Linux 2.6.29 (released in 2009)
- [Random access](https://en.wikipedia.org/wiki/Tar_%28computing%29#Random_access) \[citation needed\], with a plain `mount`
- Duplicate files are removed by default (unless `-no-duplicates` flag is on)

Cons:

- [Access Control Lists](Access_Control_Lists.md) [are not yet supported](https://docs.kernel.org/filesystems/squashfs.html#todo-list), and therefore not backed up
- Not accessible from Windows¹
- Appendable but impossible to remove things from it
- To use the disk for some other purposes, you have to destroy the backup²

> **Note:**
> 1. [squashfs-tools-ng](https://github.com/AgentD/squashfs-tools-ng) may support SquashFS image files but Windows itself does not support partitionless drives at all.
> 2. *Do not grab the [lifebuoy](https://en.wikipedia.org/wiki/Lifebuoy) when you need a [swim ring](https://en.wikipedia.org/wiki/Swim_ring).* File sharing and backup should be in separate disks. Please [buy adequate backup hardware](https://askubuntu.com/a/594861).

## Prepare the backup drive

> **Warning:**
> - All data on the backup drive will be lost.
> - All data on machine may be lost if an incorrect device file is specified.

1. Wipe out all partitions `/dev/sdBN`, then the partition table `/dev/sdB`, with [wipefs](Device_file.md#wipefs).
2. Synchronize all write caches `# sync`
3. Inform the OS of partition table changes `# partprobe`
4. Check for bad blocks:
   - If the backup drive is an [SSD](Solid_state_drive.md), use [S.M.A.R.T.](S.M.A.R.T.md).
   - If the backup drive is an HDD, use [badblocks](Badblocks.md).

## Prepare a live medium

[Installation guide#Prepare an installation medium](https://wiki.archlinux.org/title/Installation_guide#Prepare_an_installation_medium) or [archiso](https://wiki.archlinux.org/title/Archiso) to /dev/sdL

> **Note:** Creating SquashFS filesystem requires [squashfs-tools](https://archlinux.org/packages/?name=squashfs-tools), which is included in the [official Arch Linux installation image](https://archlinux.org/download/).

## Back up

[Installation guide#Boot the live environment](https://wiki.archlinux.org/title/Installation_guide#Boot_the_live_environment)

> **Tip:** If you do not have enough USB ports for both the backup drive and live medium:
> 1. Boot the live medium
> 2. When the boot loader menu appears, press 'e'
> 3. Append [copytoram](https://gitlab.archlinux.org/archlinux/archiso/-/blob/d5102724fbacb8f980db346e0caa8b5a85d9edb6/docs/README.bootparams#L26) to [kernel parameters](Kernel_parameters.md)
> 4. `# udisksctl power-off -b /dev/sdL` (requires [archiso releng](https://wiki.archlinux.org/title/Archiso#Prepare_a_custom_profile) with [udisks2](https://archlinux.org/packages/?name=udisks2) in [packages.x86_64](https://wiki.archlinux.org/title/Archiso#Selecting_packages))
> 5. Make sure the live medium stops spinning and disconnect it

Mount filesystems you would like to backup. (e.g. /dev/sdSRC to /mnt)

```
# fsck /dev/sdSRC
# mount -o ro /dev/sdSRC /mnt
```

Back up ([example script](https://github.com/Un1Gfn/archiso/blob/master/mksquashfs.sh))

> **Warning:**
> - All data on the backup drive will be lost.
> - All data on machine may be lost if an incorrect device file is specified.

```
# mksquashfs /mnt /dev/sdB \
  -not-reproducible \
  -xattrs \
  -wildcards \
  -noappend \
  -progress \
  -mem 5G \
  -e \
    var/cache/pacman/pkg \
    var/lib/pacman/sync \
    var/log/journal \
    efi \
    boot/grub \
    boot/initramfs-linux"*".img \
    boot/vmlinuz-linux
```

- **-not-reproducible**: Slightly increase backup speed
- **-noappend**: Overwrite
- **-mem**: RAM granted to mksquashfs
- **-e**: List of exclude dirs/files

## (Optional) Test backup in QEMU

Grant permission

```
$ sudo chown $USER:$USER /dev/sdB
```

Launch QEMU

> **Note:** [Kernel](Kernel.md) and [initramfs](Arch_boot_process.md#initramfs) from the host machine are used.

```
$ qemu-system-x86_64 \
  -kernel /boot/vmlinuz-linux \
  -append "root=/dev/sdB ro loglevel=3 init=/usr/lib/systemd/systemd" \
  -initrd /boot/initramfs-linux-fallback.img \
  -drive file=/dev/sdB,index=0,media=disk,format=raw \
  -m virtual_machine_ram_in_MiB \
  --enable-kvm \
  -cpu host
```

## (Optional) Inspect backup

Get backup date

```
# date --date=@"$(unsquashfs -mkfs-time /dev/sdB)"
```

More superblock information

```
# unsquashfs -stat /dev/sdB
```

Checksum

> **The factual accuracy of this article or section is disputed.** **Reason:** `unsquashfs -stat` and `df` gives different sizes (Discuss in [Talk:Full system backup with SquashFS](https://wiki.archlinux.org/title/Talk:Full_system_backup_with_SquashFS))

```
# COUNT="$(unsquashfs -stat /dev/sdB | grep -F 'Filesystem size' | cut -d' ' -f3)"
# echo "$COUNT Byte"
# numfmt --to=iec-i "$COUNT"
# head -c "$COUNT" /dev/sdB | sha1sum | tee -a sha1sum.txt
```

## Retrieve file from backup

```
# mount /dev/sdB /mnt
# cp /mnt/path/to/file /path/to/destination
```

## Restore backup

> **This article or section needs expansion.** **Reason:** Add `unsquashfs` oneliner (Discuss in [Talk:Full system backup with SquashFS](https://wiki.archlinux.org/title/Talk:Full_system_backup_with_SquashFS))

> **Note:** To make system bootable after restore:
> - fix [fstab](Fstab.md)
> - arch-chroot
>   - [regenerate the initramfs](Mkinitcpio.md#image-creation-and-activation)
>   - install and configure [boot loader](Arch_boot_process.md#boot-loader)
