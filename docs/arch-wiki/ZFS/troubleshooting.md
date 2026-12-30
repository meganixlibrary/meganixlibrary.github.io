---
title: "ZFS: Troubleshooting"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/ZFS#Troubleshooting"
license: "GFDL-1.3-or-later"
categories: ["File systems", "Oracle"]
revision: 884341
updated: "2026-09-04"
part_of: "ZFS.md"
---

# ZFS: Troubleshooting

## Creating a zpool fails

If the following error occurs then it can be fixed.

```
 the kernel failed to rescan the partition table: 16
 cannot label 'sdc': try using parted(8) and then provide a specific slice: -1
```

One reason this can occur is because ZFS expects pool creation to take less than 1 second[\[9\]](https://github.com/openzfs/zfs/issues/2582)[\[10\]](https://github.com/openzfs/zfs/issues/1646). This is a reasonable assumption under ordinary conditions, but in many situations it may take longer. Each drive will need to be cleared again before another attempt can be made.

```
# zpool labelclear /dev/sdX
# wipefs --all /dev/sdX
```

> **The factual accuracy of this article or section is disputed.** **Reason:** While the approach described below will technically work, it would be better to address the root cause. Based on the GitHub issues linked above, it looks like [Power management#Hard disk drive](../Power_management.md#hard-disk-drive) would be the most appropriate starting point. (Discuss in [Talk:ZFS](https://wiki.archlinux.org/title/Talk:ZFS))

A brute force creation can be attempted over and over again, and with some luck the ZPool creation will take less than 1 second. One cause for creation slowdown can be slow burst read writes on a drive. By reading from the disk in parallel to ZPool creation, it may be possible to increase burst speeds.

```
# dd if=/dev/sda of=/dev/null
```

This can be done with multiple drives by saving the above command for each drive to a file on separate lines and running

```
# cat $FILE | parallel
```

Then run ZPool creation at the same time.

## ZFS is using too much RAM

By default, ZFS caches file operations ([ARC](https://en.wikipedia.org/wiki/Adaptive_replacement_cache)) using up to half of available system memory on the host. To adjust the ARC size, add the following to the [Kernel parameters](../Kernel_parameters.md) list:

```
zfs.zfs_arc_max=536870912 # (for 512MiB)
```

In case that the default value of `zfs_arc_min` (1/32 of system memory) is higher than the specified `zfs_arc_max` it is needed to add also the following to the [Kernel parameters](../Kernel_parameters.md) list:

```
zfs.zfs_arc_min=268435456 # (for 256MiB, needs to be lower than zfs.zfs_arc_max)
```

You may also want to increase `zfs_arc_sys_free` instead (in this example to 8GiB):

```
# echo $((8*1024**3)) > /sys/module/zfs/parameters/zfs_arc_sys_free
```

For a more detailed description, as well as other configuration options, see [Gentoo:ZFS#ARC](https://wiki.gentoo.org/wiki/ZFS#ARC).

ZFS should release ARC as applications reserve more RAM, but some applications still [get confused](https://github.com/openzfs/zfs/issues/10255), and reported [free RAM is always wrong](https://github.com/openzfs/zfs/issues/10251). But in case all your applications work as intended and you have no problems, there is no need to change ARC settings.

## Does not contain an EFI label

The following error will occur when attempting to create a zfs filesystem,

```
/dev/disk/by-id/<id> does not contain an EFI label but it may contain partition
```

The way to overcome this is to use `-f` with the zfs create command.

## No hostid found

An error that occurs at boot with the following lines appearing before initscript output:

```
ZFS: No hostid found on kernel command line or /etc/hostid.
```

This warning occurs because the ZFS module does not have access to the spl hosted. There are two solutions, for this. Either place the spl hostid in the [kernel parameters](../Kernel_parameters.md) in the boot loader. For example, adding `spl.spl_hostid=0x00bab10c`.

The other solution is to make sure that there is a hostid in `/etc/hostid`, and then [regenerate the initramfs](../Mkinitcpio.md#image-creation-and-activation) image. Which will copy the hostid into the initramfs image.

## Pool cannot be found while booting from SAS/SCSI devices

In case you are booting a SAS/SCSI based, you might occassionally get boot problems where the pool you are trying to boot from cannot be found. A likely reason for this is that your devices are initialized too late into the process. That means that zfs cannot find any devices at the time when it tries to assemble your pool.

In this case you should force the scsi driver to wait for devices to come online before continuing. You can do this by putting this into `/etc/modprobe.d/zfs.conf`:

`/etc/modprobe.d/zfs.conf`
```
options scsi_mod scan=sync
```

Afterwards, [regenerate the initramfs](../Mkinitcpio.md#image-creation-and-activation).

This works because the zfs hook will copy the file at `/etc/modprobe.d/zfs.conf` into the initcpio which will then be used at build time.

## On boot the zfs pool does not mount stating: "pool may be in use from other system"

### Unexported pool

If the new installation does not boot because the zpool cannot be imported, chroot into the installation and properly export the zpool. See [#Emergency chroot repair with ArchZFS](tips-and-tricks.md#emergency-chroot-repair-with-archzfs).

Once inside the chroot environment, load the ZFS module and force import the zpool,

```
# zpool import -a -f
```

now export the pool:

```
# zpool export <pool>
```

To see the available pools, use,

```
# zpool status
```

It is necessary to export a pool because of the way ZFS uses the hostid to track the system the zpool was created on. The hostid is generated partly based on the network setup. During the installation in the archiso the network configuration could be different generating a different hostid than the one contained in the new installation. Once the zfs filesystem is exported and then re-imported in the new installation, the hostid is reset. See [Re: Howto zpool import/export automatically? - msg#00227](https://web.archive.org/web/20151101094022/http://osdir.com/ml/zfs-discuss/2011-06/msg00227.html).

If ZFS complains about "pool may be in use" after every reboot, properly export pool as described above, and then [regenerate the initramfs](../Mkinitcpio.md#image-creation-and-activation) in normally booted system.

### Incorrect hostid

Double check that the pool is properly exported. Exporting the zpool clears the hostid marking the ownership. So during the first boot the zpool should mount correctly. If it does not there is some other problem.

Reboot again, if the zfs pool refuses to mount it means the hostid is not yet correctly set in the early boot phase and it confuses zfs. Manually tell zfs the correct number, once the hostid is coherent across the reboots the zpool will mount correctly.

Boot using zfs_force and write down the hostid. This one is just an example.

`$ hostid`
```
0a0af0f8
```

This number have to be added to the [kernel parameters](../Kernel_parameters.md) as `spl.spl_hostid=0x0a0af0f8`. Another solution is writing the hostid inside the initram image, see the [installation guide](https://wiki.archlinux.org/title/Install_Arch_Linux_on_ZFS#Configure_systemd_ZFS_mounts) explanation about this.

Users can always ignore the check adding `zfs_force=1` in the [kernel parameters](../Kernel_parameters.md), but it is not advisable as a permanent solution.

## Devices have different sector alignment

Once a drive has become faulted it should be replaced A.S.A.P. with an identical drive.

```
# zpool replace bigdata ata-ST3000DM001-9YN166_S1F0KDGY ata-ST3000DM001-1CH166_W1F478BD -f
```

but in this instance, the following error is produced:

```
cannot replace ata-ST3000DM001-9YN166_S1F0KDGY with ata-ST3000DM001-1CH166_W1F478BD: devices have different sector alignment
```

ZFS uses the ashift option to adjust for physical block size. When replacing the faulted disk, ZFS is attempting to use `ashift=12`, but the faulted disk is using a different ashift (probably `ashift=9`) and this causes the resulting error.

For Advanced Format disks with 4 KiB block size, an `ashift` of `12` is recommended for best performance. See [OpenZFS FAQ: Performance Considerations](https://openzfs.github.io/openzfs-docs/Project%20and%20Community/FAQ.html#performance-considerations) and [ZFS and Advanced Format disks](https://web.archive.org/web/20170913063528/https://wiki.illumos.org/display/illumos/ZFS+and+Advanced+Format+disks).

Use zdb to find the ashift of the zpool: `zdb` , then use the `-o` argument to set the ashift of the replacement drive:

```
# zpool replace bigdata ata-ST3000DM001-9YN166_S1F0KDGY ata-ST3000DM001-1CH166_W1F478BD -o ashift=9 -f
```

Check the zpool status for confirmation:

`# zpool status -v`
```
pool: bigdata
state: DEGRADED
status: One or more devices is currently being resilvered.  The pool will
        continue to function, possibly in a degraded state.
action: Wait for the resilver to complete.
scan: resilver in progress since Mon Jun 16 11:16:28 2014
    10.3G scanned out of 5.90T at 81.7M/s, 20h59m to go
    2.57G resilvered, 0.17% done
config:

        NAME                                   STATE     READ WRITE CKSUM
        bigdata                                DEGRADED     0     0     0
        raidz1-0                               DEGRADED     0     0     0
            replacing-0                        OFFLINE      0     0     0
            ata-ST3000DM001-9YN166_S1F0KDGY    OFFLINE      0     0     0
            ata-ST3000DM001-1CH166_W1F478BD    ONLINE       0     0     0  (resilvering)
            ata-ST3000DM001-9YN166_S1F0JKRR    ONLINE       0     0     0
            ata-ST3000DM001-9YN166_S1F0KBP8    ONLINE       0     0     0
            ata-ST3000DM001-9YN166_S1F0JTM1    ONLINE       0     0     0

errors: No known data errors
```

## Pool resilvering stuck/restarting/slow?

According to [ZFS issue #840](https://github.com/openzfs/zfs/issues/840), this is a known issue since 2012 with ZFS-ZED which causes the resilvering process to constantly restart, sometimes get stuck and be generally slow for some hardware. The simplest mitigation is to stop zfs-zed.service until the resilver completes.

## Fix slow boot caused by failed import of unavailable pools in the initramfs zpool.cache

Your boot time can be significantly impacted if you update your intitramfs (eg when doing a kernel update) when you have additional but non-permanently attached pools imported because these pools will get added to your initramfs zpool.cache and ZFS will attempt to import these extra pools on every boot, regardless of whether you have exported it and removed it from your regular zpool.cache.

If you notice ZFS trying to import unavailable pools at boot, first run:

```
# zdb -C
```

To check your zpool.cache for pools you do not want imported at boot. If this command is showing (a) additional, currently unavailable pool(s), run:

```
# zpool set cachefile=/etc/zfs/zpool.cache zroot
```

To clear the zpool.cache of any pools other than the pool named zroot. Sometimes there is no need to refresh your zpool.cache, but instead all you need to do is [regenerate the initramfs](../Mkinitcpio.md#image-creation-and-activation).

## ZFS Command History

ZFS logs changes to a pool's structure natively as a log of executed commands in a ring buffer (which cannot be turned off). The log may be helpful when restoring a degraded or failed pool.

`# zpool history zpool`
```
History for 'zpool':
2023-02-19.16:28:44 zpool create zpool raidz1 /scratch/disk_1.img /scratch/disk_2.img /scratch/disk_3.img
2023-02-19.16:31:29 zfs set compression=lz4 zpool
2023-02-19.16:41:45 zpool scrub zpool
2023-02-19.17:00:57 zpool replace zpool /scratch/disk_1.img /scratch/bigger_disk_1.img
2023-02-19.17:01:34 zpool scrub zpool
2023-02-19.17:01:42 zpool replace zpool /scratch/disk_2.img /scratch/bigger_disk_2.img
2023-02-19.17:01:46 zpool replace zpool /scratch/disk_3.img /scratch/bigger_disk_3.img
```
