---
title: "High Level Design"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/filesystems/ext4/overview.html"
license: "GPL-2.0-only"
---

# High Level Design

An ext4 file system is split into a series of block groups. To reduce performance difficulties due to fragmentation, the block allocator tries very hard to keep each file's blocks within the same group, thereby reducing seek times. The size of a block group is specified in `sb.s_blocks_per_group` blocks, though it can also calculated as 8 \* `block_size_in_bytes`. With the default block size of 4KiB, each group will contain 32,768 blocks, for a length of 128MiB. The number of block groups is the size of the device divided by the size of a block group.

All fields in ext4 are written to disk in little-endian order. HOWEVER, all fields in jbd2 (the journal) are written to disk in big-endian order.

- [Blocks](blocks.md)
- [Block Groups](blockgroup.md)
- [Special inodes](special_inodes.md)
- [Block and Inode Allocation Policy](allocators.md)
- [Checksums](checksums.md)
- [Bigalloc](bigalloc.md)
- [Inline Data](inlinedata.md)
- [Large Extended Attribute Values](eainode.md)
- [Verity files](verity.md)
- [Atomic Block Writes](atomic_writes.md)
