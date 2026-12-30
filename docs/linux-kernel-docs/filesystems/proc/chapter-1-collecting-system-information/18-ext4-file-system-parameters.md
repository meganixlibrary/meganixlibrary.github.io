---
title: "The /proc Filesystem: Chapter 1: Collecting System Information: 1.8 Ext4 file system parameters"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/filesystems/proc.html#ext4-file-system-parameters"
license: "GPL-2.0-only"
part_of: "filesystems/proc/chapter-1-collecting-system-information.md"
---

# The /proc Filesystem: Chapter 1: Collecting System Information: 1.8 Ext4 file system parameters

Information about mounted ext4 file systems can be found in /proc/fs/ext4. Each mounted filesystem will have a directory in /proc/fs/ext4 based on its device name (i.e., /proc/fs/ext4/hdc or /proc/fs/ext4/sda9 or /proc/fs/ext4/dm-0). The files in each per-device directory are shown in Table 1-12, below.

**Table 1-12: Files in /proc/fs/ext4/\<devname>**

|           |                                                            |
|-----------|------------------------------------------------------------|
| File      | Content                                                    |
| mb_groups | details of multiblock allocator buddy cache of free blocks |
