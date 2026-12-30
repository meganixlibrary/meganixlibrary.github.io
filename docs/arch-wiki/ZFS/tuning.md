---
title: "ZFS: Tuning"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/ZFS#Tuning"
license: "GFDL-1.3-or-later"
categories: ["File systems", "Oracle"]
revision: 884341
updated: "2026-09-04"
part_of: "ZFS.md"
---

# ZFS: Tuning

## General

ZFS pools and datasets can be further adjusted using parameters.

> **Note:** All settable properties, with the exception of quotas and reservations, inherit their value from the parent dataset.

To retrieve the current pool parameter status:

```
# zfs get all <pool>
```

To retrieve the current dataset parameter status:

```
# zfs get all <pool>/<dataset>
```

To disable access time (atime), which is enabled by default:

```
# zfs set atime=off <pool>
```

To disable access time (atime) on a particular dataset:

```
# zfs set atime=off <pool>/<dataset>
```

An alternative to turning off atime completely, `relatime` is available. This brings the default ext4/XFS atime semantics to ZFS, where access time is only updated if the modified time or changed time changes, or if the existing access time has not been updated within the past 24 hours. It is a compromise between `atime=off` and `atime=on`. This property *only* takes effect if `atime` is `on`:

```
# zfs set atime=on <pool>
# zfs set relatime=on <pool>
```

Compression is just that, transparent compression of data. ZFS supports a few different algorithms, presently lz4 is the default, *gzip* is also available for seldom-written yet highly-compressible data; consult the [OpenZFS Wiki](https://openzfs.github.io/openzfs-docs/Performance%20and%20Tuning/Workload%20Tuning.html) for more details.

To enable compression:

```
# zfs set compression=on <pool>
```

To reset a property of a pool and/or dataset to its default state, use `zfs inherit`:

```
# zfs inherit -rS atime <pool>
# zfs inherit -rS atime <pool>/<dataset>
```

> **Warning:** Using the `-r` flag will recursively reset all datasets of the zpool.

## Scrubbing

Whenever data is read and ZFS encounters an error, it is silently repaired when possible, rewritten back to disk and logged so you can obtain an overview of errors on your pools. There is no fsck or equivalent tool for ZFS. Instead, ZFS supports a feature known as scrubbing. This traverses through all the data in a pool and verifies that all blocks can be read.

To scrub a pool:

```
# zpool scrub <pool>
```

To cancel a running scrub:

```
# zpool scrub -s <pool>
```

### How often should I do this?

From the Oracle blog post [Disk Scrub - Why and When?](https://blogs.oracle.com/wonders-of-zfs-storage/disk-scrub-why-and-when-v2):

This question is challenging for Support to answer, because as always the true answer is "It Depends". So before I offer a general guideline, here are a few tips to help you create an answer more tailored to your use pattern.

- What is the expiration of your oldest backup? You should probably scrub your data at least as often as your oldest tapes expire so that you have a known-good restore point.
- How often are you experiencing disk failures? While the recruitment of a hot-spare disk invokes a "resilver" -- a targeted scrub of just the VDEV which lost a disk -- you should probably scrub at least as often as you experience disk failures on average in your specific environment.
- How often is the oldest piece of data on your disk read? You should scrub occasionally to prevent very old, very stale data from experiencing bit-rot and dying without you knowing it.

If any of your answers to the above are "I do not know", the general guideline is: you should probably be scrubbing your zpool at least once per month. It is a schedule that works well for most use cases, provides enough time for scrubs to complete before starting up again on all but the busiest & most heavily-loaded systems, and even on very large zpools (192+ disks) should complete fairly often between disk failures.

In the [ZFS Administration Guide](https://pthree.org/2012/12/11/zfs-administration-part-vi-scrub-and-resilver/) by Aaron Toponce, he advises to scrub consumer disks once a week.

### Start with a service or timer

> **Note:** Starting with OpenZFS 2.1.3 weekly and monthly [systemd](../Systemd.md) timers/services are included. To use these [enable](../Help/Reading.md#control-of-systemd-units)/[start](../Help/Reading.md#control-of-systemd-units) `zfs-scrub-weekly@pool-to-scrub.timer` or `zfs-scrub-monthly@pool-to-scrub.timer` for the desired pool.

Using a [systemd](../Systemd.md) timer/service it is possible to automatically scrub pools.

To perform scrubbing monthly on a particular pool:

`/etc/systemd/system/zfs-scrub@.timer`
```
[Unit]
Description=Monthly zpool scrub on %i

[Timer]
OnCalendar=monthly
AccuracySec=1h
Persistent=true

[Install]
WantedBy=multi-user.target
```

`/etc/systemd/system/zfs-scrub@.service`
```
[Unit]
Description=zpool scrub on %i

[Service]
Nice=19
IOSchedulingClass=idle
KillSignal=SIGINT
ExecStart=/usr/bin/zpool scrub %i

[Install]
WantedBy=multi-user.target
```

[Enable](../Help/Reading.md#control-of-systemd-units)/[start](../Help/Reading.md#control-of-systemd-units) `zfs-scrub@pool-to-scrub.timer` unit for monthly scrubbing the specified zpool.

## Enabling TRIM

To quickly query your vdevs [TRIM](../Solid_state_drive.md#trim) support, you can include trimming information in `zpool status` with `-t`.

`$ zpool status -t tank`
```
pool: tank
 state: ONLINE
  scan: none requested
 config:

	NAME                                     STATE     READ WRITE CKSUM
	tank                                     ONLINE       0     0     0
	  ata-ST31000524AS_5RP4SSNR-part1        ONLINE       0     0     0  (trim unsupported)
	  ata-CT480BX500SSD1_2134A59B933D-part1  ONLINE       0     0     0  (untrimmed)

errors: No known data errors
```

ZFS is capable of trimming supported vdevs either on-demand or periodically via the `autotrim` property.

Manually performing a TRIM operation on a zpool:

```
 # zpool trim <zpool>
```

Enabling periodic trimming on all supported vdevs in a pool:

```
 # zpool set autotrim=on <zpool>
```

> **Note:**
> - Because of how the automatic TRIM and a full `zpool trim` differ in their operation, [it can make sense to run a manual trim occasionally](https://github.com/openzfs/zfs/commit/1b939560be5c51deecf875af9dada9d094633bf7).
> - Starting with OpenZFS 2.2.0 weekly and monthly [systemd](../Systemd.md) timers/services are included (See [\[6\]](https://github.com/openzfs/zfs/commit/482505fd4219a4c3a91f2857199436df27ad687e)). To use these [enable/start](../Help/Reading.md#control-of-systemd-units) `zfs-trim-weekly@pool-to-trim.timer` or `zfs-trim-monthly@pool-to-trim.timer` for the desired pool.

To perform a full `zpool trim` monthly on a particular pool using a [systemd](../Systemd.md) timer/service:

`/etc/systemd/system/zfs-trim@.timer`
```
[Unit]
Description=Monthly zpool trim on %i

[Timer]
OnCalendar=monthly
AccuracySec=1h
Persistent=true

[Install]
WantedBy=multi-user.target
```

`/etc/systemd/system/zfs-trim@.service`
```
[Unit]
Description=zpool trim on %i
Documentation=man:zpool-trim(8)
Requires=zfs.target
After=zfs.target
ConditionACPower=true
ConditionPathIsDirectory=/sys/module/zfs

[Service]
Nice=19
IOSchedulingClass=idle
KillSignal=SIGINT
ExecStart=/bin/sh -c '\
if /usr/bin/zpool status %i | grep "trimming"; then\
exec /usr/bin/zpool wait -t trim %i;\
else exec /usr/bin/zpool trim -w %i; fi'
ExecStop=-/bin/sh -c '/usr/bin/zpool trim -s %i 2>/dev/null || true'

[Install]
WantedBy=multi-user.target
```

[Enable/start](../Help/Reading.md#control-of-systemd-units) `zfs-trim@pool-to-trim.timer` unit for monthly trimming of the specified zpool.

## SSD Caching

If your pool has no configured log devices, ZFS reserves space on the pool's data disks for its intent log (the ZIL, also called SLOG). If your data disks are slow (e.g. HDD) it is highly recommended to configure the ZIL on solid state drives for better write performance and also to consider a layer 2 adaptive replacement cache (L2ARC). The process to add them is very similar to adding a new VDEV.

All of the below references to device-id are the IDs from `/dev/disk/by-id/*`.

### ZIL

To add a mirrored ZIL:

```
 # zpool add <pool> log mirror <device-id-1> <device-id-2>
```

Or to add a single device ZIL (unsafe):

```
 # zpool add <pool> log <device-id>
```

Because the ZIL device stores data that has not been written to the pool, it is important to use devices that can finish writes when power is lost. It is also important to use redundancy, since a device failure can cause data loss. In addition, the ZIL is only used for sync writes, so may not provide any performance improvement when your data drives are as fast as your ZIL drive(s).

### L2ARC

To add L2ARC:

```
# zpool add <pool> cache <device-id>
```

L2ARC is only a read cache, so redundancy is unnecessary. Since [ZFS version 2.0.0](https://github.com/openzfs/zfs/releases/tag/zfs-2.0.0), L2ARC is persisted across reboots.[\[7\]](https://github.com/openzfs/zfs/pull/9582)

L2ARC is generally only useful in workloads where the amount of hot data is **bigger** than system memory, but small enough to fit into L2ARC. The L2ARC is indexed by the ARC in system memory, consuming 70 bytes per record (default 128KiB). Thus, the equation for RAM usage is:

```
(L2ARC size) / (recordsize) * 70 bytes
```

Because of this, L2ARC can, in certain workloads, harm performance as it takes memory away from ARC.

## ZVOLs

ZFS volumes (ZVOLs) can suffer from the same block size-related issues as RDBMSes, but it is worth noting that the default recordsize for ZVOLs is 8 KiB already. If possible, it is best to align any partitions contained in a ZVOL to your recordsize (current versions of fdisk and gdisk by default automatically align at 1MiB segments, which works), and file system block sizes to the same size. Other than this, you might tweak the **recordsize** to accommodate the data inside the ZVOL as necessary (though 8 KiB tends to be a good value for most file systems, even when using 4 KiB blocks on that level).

### RAIDZ and Advanced Format physical disks

Each block of a ZVOL gets its own parity disks, and if you have physical media with logical block sizes of 4096B, 8192B, or so on, the parity needs to be stored in whole physical blocks, and this can drastically increase the space requirements of a ZVOL, requiring 2× or more physical storage capacity than the ZVOL's logical capacity. Setting the **recordsize** to 16k or 32k can help reduce this footprint drastically.

See [OpenZFS issue #1807](https://github.com/openzfs/zfs/issues/1807) for details.

## I/O Scheduler

While ZFS is expected to work well with modern schedulers including, `mq-deadline`, and `none`, experimenting with [manually setting](../Improving_performance.md#changing-io-scheduler) the I/O scheduler on ZFS disks may yield performance gains. The ZFS recommendation is "\[...\] users leave the default scheduler ["unless you're encountering a specific problem, or have clearly measured a performance improvement for your workload"](https://github.com/openzfs/zfs/issues/9778#issuecomment-569347505)"[\[8\]](https://openzfs.github.io/openzfs-docs/Performance%20and%20Tuning/Module%20Parameters.html#zfs-vdev-scheduler)
