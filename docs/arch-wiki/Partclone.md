---
title: "Partclone"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Partclone"
license: "GFDL-1.3-or-later"
categories: ["File systems"]
revision: 876207
updated: "2026-05-23"
---

# Partclone

**Related articles**

- [Disk cloning](Disk_cloning.md)

[Partclone](https://partclone.org), like the well-known [Partimage](https://www.partimage.org/Main_Page), can be used to back up and restore a partition while considering only used blocks.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [partclone](https://archlinux.org/packages/?name=partclone) package.

## Using Partclone with an ext4-formatted partition

### Without compression

To backup **without** compression:

```
# partclone.ext4 -c -s /dev/sda1 -o ~/image_sda1.pcl
```

To restore it:

```
# partclone.ext4 -r -s ~/image_sda1.pcl -o /dev/sda1
```

### With compression

To backup **with** compression:

```
# partclone.ext4 -c -s /dev/sda1 | lz4 -z > ~/image_sda1.pcl.lz4
```

> **Tip:** For maximum compression use `lz4 -z -12`, or experiment with other [compression tools](Archiving_and_compression.md#compression-tools).

To restore it:

```
# lz4 -d -c ~/image_sda1.pcl.lz4 | partclone.ext4 -r -o /dev/sda1
```
