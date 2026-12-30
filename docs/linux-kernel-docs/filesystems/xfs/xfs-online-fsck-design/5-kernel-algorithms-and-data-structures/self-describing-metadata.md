---
title: "XFS Online Fsck Design: 5. Kernel Algorithms and Data Structures: Self Describing Metadata"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/filesystems/xfs/xfs-online-fsck-design.html#self-describing-metadata"
license: "GPL-2.0-only"
part_of: "filesystems/xfs/xfs-online-fsck-design/5-kernel-algorithms-and-data-structures.md"
---

# XFS Online Fsck Design: 5. Kernel Algorithms and Data Structures: Self Describing Metadata

Starting with XFS version 5 in 2012, XFS updated the format of nearly every ondisk block header to record a magic number, a checksum, a universally "unique" identifier (UUID), an owner code, the ondisk address of the block, and a log sequence number. When loading a block buffer from disk, the magic number, UUID, owner, and ondisk address confirm that the retrieved block matches the specific owner of the current filesystem, and that the information contained in the block is supposed to be found at the ondisk address. The first three components enable checking tools to disregard alleged metadata that doesn't belong to the filesystem, and the fourth component enables the filesystem to detect lost writes.

Whenever a file system operation modifies a block, the change is submitted to the log as part of a transaction. The log then processes these transactions marking them done once they are safely persisted to storage. The logging code maintains the checksum and the log sequence number of the last transactional update. Checksums are useful for detecting torn writes and other discrepancies that can be introduced between the computer and its storage devices. Sequence number tracking enables log recovery to avoid applying out of date log updates to the filesystem.

These two features improve overall runtime resiliency by providing a means for the filesystem to detect obvious corruption when reading metadata blocks from disk, but these buffer verifiers cannot provide any consistency checking between metadata structures.

For more information, please see the documentation for [Documentation/filesystems/xfs/xfs-self-describing-metadata.rst](../../xfs-self-describing-metadata.md)
