---
title: "Btrfs: Troubleshooting"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Btrfs#Troubleshooting"
license: "GFDL-1.3-or-later"
categories: ["File systems"]
revision: 887521
updated: "2026-10-11"
part_of: "Btrfs.md"
---

# Btrfs: Troubleshooting

See the [Btrfs Troubleshooting pages](https://btrfs.readthedocs.io/en/latest/trouble-index.html) and [Btrfs Problem FAQ](https://archive.kernel.org/oldwiki/btrfs.wiki.kernel.org/index.php/Problem_FAQ.html) for general troubleshooting.

## GRUB

### Partition offset

The offset problem may happen when you try to embed `core.img` into a partitioned disk. It means that [it is OK](https://wiki.archlinux.org/title/Special:Diff/319474) to embed GRUB's `core.img` into a Btrfs pool on a partitionless disk (e.g. `/dev/sdX`) directly.

[GRUB](../GRUB.md) can boot Btrfs partitions, however the module may be larger than other [file systems](../File_systems.md). And the `core.img` file made by `grub-install` may not fit in the first 63 sectors (31.5KiB) of the drive between the MBR and the first partition. Up-to-date partitioning tools such as `fdisk` and `gdisk` avoid this issue by offsetting the first partition by roughly 1MiB or 2MiB.

## Long boot time

Sometimes a large (> 4TB) Btrfs volume can take a long time to mount, slowing down boots. Changing the group tree to block group tree can help with that

```
# btrfstune --convert-to-block-group-tree /dev/sdX
```

## Mounting timed out

Sometimes, especially with large RAID1 arrays, mounting might time out during boot with a journal message such as:

```
Jan 25 18:05:12 host systemd[1]: storage.mount: Mounting timed out. Terminating.
Jan 25 18:05:46 host systemd[1]: storage.mount: Mount process exited, code=killed, status=15/TERM
Jan 25 18:05:46 host systemd[1]: storage.mount: Failed with result 'timeout'.
Jan 25 18:05:46 host systemd[1]: Failed to mount /data.
Jan 25 18:05:46 host systemd[1]: Startup finished in 32.943s (firmware) + 3.097s (loader) + 7.247s (kernel)>
Jan 25 18:05:46 host kernel: BTRFS error (device sda): open_ctree failed
```

This can easily be worked around by providing a longer timeout via the systemd-specific mount option `x-systemd.mount-timeout` in [fstab](../Fstab.md). For example:

```
UUID=xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx  /data  btrfs  rw,relatime,x-systemd.mount-timeout=5min  0 0
```

## BTRFS: open_ctree failed

> **The factual accuracy of this article or section is disputed.** **Reason:** The status is old. Replacing udev hook with systemd makes no sense since they both use systemd-udevd. (Discuss in [Talk:Btrfs](https://wiki.archlinux.org/title/Talk:Btrfs))

As of November 2014, there seems to be a bug in [systemd](../Systemd.md) or [mkinitcpio](../Mkinitcpio.md) causing the following error on systems with multi-device Btrfs file system using the `btrfs` hook in `mkinitcpio.conf`:

```
BTRFS: open_ctree failed
mount: wrong fs type, bad option, bad superblock on /dev/sdb2, missing codepage or helper program, or other error

In some cases, useful info is found in syslog - try dmesg|tail or so.

You are now being dropped into an emergency shell.
```

A workaround is to remove `btrfs` from the `HOOKS` array in `/etc/mkinitcpio.conf` and instead add `btrfs` to the `MODULES` array. Then [regenerate the initramfs](../Mkinitcpio.md#image-creation-and-activation) and reboot.

You will get the same error if you try to mount a raid array without one of the devices. In that case, you must add the `degraded` mount option to `/etc/fstab`. If your root resides on the array, you must also add `rootflags=degraded` to your [kernel parameters](../Kernel_parameters.md).

As of August 2016, a potential workaround for this bug is to mount the array by a single drive only in `/etc/fstab`, and allow Btrfs to discover and append the other drives automatically. Group-based identifiers such as UUID and LABEL appear to contribute to the failure. For example, a two-device RAID1 array consisting of 'disk1' and disk2' will have a UUID allocated to it, but instead of using the UUID, use only `/dev/mapper/disk1` in `/etc/fstab`. For a more detailed explanation, see the following [blog post](https://web.archive.org/web/20161108175034/http://blog.samcater.com/fix-for-btrfs-open_ctree-failed-when-running-root-fs-on-raid-1-or-raid10-arch-linux/).

Another possible workaround is to remove the `udev` hook in [mkinitcpio.conf](../Mkinitcpio.md#configuration) and replace it with the `systemd` hook. In this case, `btrfs` should *not* be in the `HOOKS` or `MODULES` arrays.

See the [original forums thread](https://bbs.archlinux.org/viewtopic.php?id=189845) and [FS#42884](https://bugs.archlinux.org/task/42884) for further information and discussion.

## btrfs check

> **This article or section is out of date.** **Reason:** The "heavy development" status is old. (Discuss in [Talk:Btrfs](https://wiki.archlinux.org/title/Talk:Btrfs))

> **Warning:** Since Btrfs is under heavy development, especially the `btrfs check` command, it is highly recommended to create a [backup](../System_maintenance.md#backup) and consult [btrfs-check(8)](https://man.archlinux.org/man/btrfs-check.8) before executing `btrfs check` with the `--repair` switch.

The [btrfs-check(8)](https://man.archlinux.org/man/btrfs-check.8) command can be used to check or repair an unmounted Btrfs file system. However, this repair tool is still immature and not able to repair certain file system errors even those that do not render the file system unmountable.

## Constant drive activity

Since the [kernel](../Kernel.md) version 6.2, `discard=async` [mount(8)](https://man.archlinux.org/man/mount.8) option is set by default. This [has been reported](https://lore.kernel.org/linux-btrfs/Y%2F%2Bn1wS%2F4XAH7X1p@nz/#r) to cause constant drive activity on some drives even while idle, as the discard queue is filled faster than it is processed. This can cause increased power usage, especially on NVMe-based drives.

As of kernel version 6.3, the default discard `iops_limit` has been changed from 10 to 1000 to address this issue. You can manually set it to a desired value on an old kernel version, e.g.

```
# echo 1000 > /sys/fs/btrfs/uuid/discard/iops_limit
```

Where `uuid` is the UUID of the Btrfs file system. The limit of `1000` will need to be tuned experimentally.

To set the parameter on boot, [systemd-tmpfiles](../Systemd.md#systemd-tmpfiles---temporary-files) may be used, e.g. by creating the following file:

`/etc/tmpfiles.d/btrfs-discard.conf`
```
w /sys/fs/btrfs/uuid/discard/iops_limit - - - - 1000
```

Alternatively, one can disable asynchronous discard altogether by mounting using the `nodiscard` mount option in [fstab](../Fstab.md), and instead use [Periodic TRIM](../Solid_state_drive.md#periodic-trim).

## Device total_bytes should be at most X but found Y

If a drive has been moved from another computer or the order of devices has changed, and the difference in sizes reported is tiny (at most megabytes), it is possible [HPA (Host Protected Area)](https://en.wikipedia.org/wiki/Host_protected_area) is in effect.

To verify if HPA is enabled, use [hdparm](https://archlinux.org/packages/?name=hdparm):

```
# hdparm -N DEVICE
```

The output provides two numbers: the number of visible sectors and the actual number of sectors. If they differ, HPA is enabled.

If motherboard sets this forcefully and the firmware provides no option to turn that off, the only option is to shrink the affected file system. This is most easily done on the original computer, or on any machine that does not apply HPA.

## No space left on device

The blog post [Fixing Btrfs Filesystem Full Problems](https://marc.merlins.org/perso/btrfs/post_2014-05-04_Fixing-Btrfs-Filesystem-Full-Problems.html) suggests and explains the following checks/steps:

1. Clear space now (remove historical snapshots)
2. Is your filesystem really full? Mis-balanced metadata and/or data chunks (run `btrfs balance`)
3. Is your filesystem really full? Mis-balanced data chunks
4. Is your filesystem really full? Mis-balanced metadata
5. Balance cannot run because the filesystem is full (temporarily add a device such as USB key or loop device to the btrfs filesystem using `btrfs device add` before running `btrfs balance`)

For more up-to-date instructions regarding ENOSPC ("Out of disk space"), see [ENOSPC - No available disk space | Forza's Ramblings](https://wiki.tnonline.net/w/Btrfs/ENOSPC).

## Warning about device extents that are inside the reserved range

Btrfs filesystems created prior v4.1 btrfs-progs may produce a warning in the kernel log:

```
kernel: BTRFS warning (device dm-0): devid 1 physical 0 len 4194304 inside the reserved space
```

because Btrfs has now reserved the first 1MiB for the primary super block (at 64KiB offset) and bootloaders. To resolve the warning, start a dedicated filesystem balance for the respective *devid*:

```
# btrfs balance start --force -sdrange=0..1048576,devid=1 /mnt/filesystem
```

More details, before and after, gives `btrfs inspect-internal list-chunks`. [\[20\]](https://github.com/torvalds/linux/commit/3613249a1b30ef6f7a7566e39878ea550af51049) [\[21\]](https://unix.stackexchange.com/questions/793746/what-does-btrfs-warning-device-nvme0n1p7-devid-1-physical-0-len-4194304-insi)
