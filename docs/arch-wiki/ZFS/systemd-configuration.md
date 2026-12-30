---
title: "ZFS: systemd configuration"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/ZFS#systemd_configuration"
license: "GFDL-1.3-or-later"
categories: ["File systems", "Oracle"]
revision: 884341
updated: "2026-09-04"
part_of: "ZFS.md"
---

# ZFS: systemd configuration

For ZFS to live by its "zero administration" namesake, you probably want the pools to be automatically imported at boot time. To [do so](https://github.com/archzfs/archzfs/issues/72), [enable](../Help/Reading.md#control-of-systemd-units):

- `zfs.target` as the overarching reference point for other units to depend on,
- `zfs-import.target` as it provides the proper ordering[\[1\]](https://github.com/openzfs/zfs/pull/6822),
- `zfs-import-cache.service` to import the pools.

`zfs-import-cache.service` imports the zfs pools by reading the file `/etc/zfs/zpool.cache`. For each [imported pool](storage-pools.md#importing-a-pool-created-by-id) you want automatically imported by `zfs-import-cache.service`, execute:

```
# zpool set cachefile=/etc/zfs/zpool.cache pool
```

To actually mount the ZFS file systems (without listing the ZFS file systems in `/etc/fstab`), you have choices described in the following sections.

## zfs-mount.service

In order to mount ZFS file systems automatically on boot you need to [enable](../Help/Reading.md#control-of-systemd-units) `zfs-mount.service`.

> **Note:**
> - This does not work with separated `/var` dataset because it does not get mounted early enough. Instead you should use [zfs-mount-generator](systemd-configuration.md#zfs-mount-generator) option. See [OpenZFS issue #3768](https://github.com/openzfs/zfs/issues/3768) for more information.
> - It appears that the ZFS module is loaded too late for using this method, see [BBS#274044](https://bbs.archlinux.org/viewtopic.php?id=274044) and [Talk:ZFS#zfs hook in mkinitcpio.conf](https://wiki.archlinux.org/title/Talk:ZFS#zfs_hook_in_mkinitcpio.conf). The workaround is to use the `ZFS` [mkinitcpio](../Mkinitcpio.md) hook.

## zfs-mount-generator

You can also use the zfs-mount-generator to create systemd mount units for your ZFS file systems at boot. systemd will automatically mount the filesystems based on the mount units without having to use the `zfs-mount.service`. To do that, you need to:

1. Create the `/etc/zfs/zfs-list.cache` directory.
2. Enable the ZFS Event Daemon(ZED) script (called a ZEDLET) required to create a list of mountable ZFS file systems. (This link is created automatically if you are using OpenZFS >= 2.0.0.)
   ```
   # ln -s /usr/lib/zfs/zed.d/history_event-zfs-list-cacher.sh /etc/zfs/zed.d
   ```
3. [Enable](../Help/Reading.md#control-of-systemd-units) `zfs.target` and [enable/start](../Help/Reading.md#control-of-systemd-units) the ZFS Event Daemon (`zfs-zed.service`). This service is responsible for running the script in the previous step.
4. You need to create an empty file named after your pool in `/etc/zfs/zfs-list.cache`. The ZEDLET will only update the list of filesystems if the file for the pool already exists.
   ```
   # touch /etc/zfs/zfs-list.cache/<pool-name>
   ```
5. Check the contents of `/etc/zfs/zfs-list.cache/<pool-name>`. If it is empty, make sure that the `zfs-zed.service` is running and just change the canmount property of any of your ZFS filesystem by running:
   ```
   # zfs set canmount=off zroot/fs1
   ```

   This change causes ZFS to raise an event which is captured by ZED, which in turn runs the ZEDLET to update the file in `/etc/zfs/zfs-list.cache`. If the file in `/etc/zfs/zfs-list.cache` is updated, you can set the `canmount` property of the filesystem back by running:
   ```
   # zfs set canmount=on zroot/fs1
   ```

You need to add a file in `/etc/zfs/zfs-list.cache` for each ZFS pool in your system. Make sure the [required units and targets](systemd-configuration.md) are enabled.
