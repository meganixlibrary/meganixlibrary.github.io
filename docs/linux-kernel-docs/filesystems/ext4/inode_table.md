---
title: "Inode Table"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/filesystems/ext4/inode_table.html"
license: "GPL-2.0-only"
---

# Inode Table

Inode tables are statically allocated at mkfs time. Each block group descriptor points to the start of the table, and the superblock records the number of inodes per group. See [inode documentation](inodes.md) for more information on inode table layout.
