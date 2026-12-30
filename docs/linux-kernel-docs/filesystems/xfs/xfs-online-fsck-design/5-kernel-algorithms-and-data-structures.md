---
title: "XFS Online Fsck Design: 5. Kernel Algorithms and Data Structures"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/filesystems/xfs/xfs-online-fsck-design.html#kernel-algorithms-and-data-structures"
license: "GPL-2.0-only"
part_of: "filesystems/xfs/xfs-online-fsck-design.md"
---

# XFS Online Fsck Design: 5. Kernel Algorithms and Data Structures

This section discusses the key algorithms and data structures of the kernel code that provide the ability to check and repair metadata while the system is running. The first chapters in this section reveal the pieces that provide the foundation for checking metadata. The remainder of this section presents the mechanisms through which XFS regenerates itself.

## Parts of this page

- [Self Describing Metadata](5-kernel-algorithms-and-data-structures/self-describing-metadata.md)
- [Reverse Mapping](5-kernel-algorithms-and-data-structures/reverse-mapping.md)
- [Checking and Cross-Referencing](5-kernel-algorithms-and-data-structures/checking-and-cross-referencing.md)
- [Eventual Consistency vs. Online Fsck](5-kernel-algorithms-and-data-structures/eventual-consistency-vs-online-fsck.md)
- [Pageable Kernel Memory](5-kernel-algorithms-and-data-structures/pageable-kernel-memory.md)
- [Bulk Loading of Ondisk B+Trees](5-kernel-algorithms-and-data-structures/bulk-loading-of-ondisk-btrees.md)
- [Reaping Old Metadata Blocks](5-kernel-algorithms-and-data-structures/reaping-old-metadata-blocks.md)
- [Inode Record Repairs](5-kernel-algorithms-and-data-structures/inode-record-repairs.md)
- [Quota Record Repairs](5-kernel-algorithms-and-data-structures/quota-record-repairs.md)
- [Freezing to Fix Summary Counters](5-kernel-algorithms-and-data-structures/freezing-to-fix-summary-counters.md)
- [Full Filesystem Scans](5-kernel-algorithms-and-data-structures/full-filesystem-scans.md)
- [Staging Repairs with Temporary Files on Disk](5-kernel-algorithms-and-data-structures/staging-repairs-with-temporary-files-on-disk.md)
- [Logged File Content Exchanges](5-kernel-algorithms-and-data-structures/logged-file-content-exchanges.md)
- [Fixing Directories](5-kernel-algorithms-and-data-structures/fixing-directories.md)
- [The Orphanage](5-kernel-algorithms-and-data-structures/the-orphanage.md)
