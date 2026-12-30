---
title: "ZFS: Usage examples"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/ZFS#Usage_examples"
license: "GFDL-1.3-or-later"
categories: ["File systems", "Oracle"]
revision: 884341
updated: "2026-09-04"
part_of: "ZFS.md"
---

# ZFS: Usage examples

ZFS is considered a "zero administration" file system by its creators; therefore, configuring ZFS is very straight forward. Configuration is done primarily with two commands: [zfs(8)](https://openzfs.github.io/openzfs-docs/man/master/8/zfs.8.html) and [zpool(8)](https://openzfs.github.io/openzfs-docs/man/master/8/zpool.8.html).

Users wishing to experiment with ZFS on [file](https://openzfs.github.io/openzfs-docs/man/master/7/zpoolconcepts.7.html#file) virtual devices ("vdevs") with no possibility of real data loss are encouraged to see the [/Virtual disks](Virtual_disks.md) article. Common tasks like building a RAIDZ array, purposefully corrupting data and recovering it, snapshotting datasets, etc. are covered.
