---
title: "XFS Online Fsck Design: 5. Kernel Algorithms and Data Structures: Logged File Content Exchanges"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/filesystems/xfs/xfs-online-fsck-design.html#logged-file-content-exchanges"
license: "GPL-2.0-only"
part_of: "filesystems/xfs/xfs-online-fsck-design/5-kernel-algorithms-and-data-structures.md"
---

# XFS Online Fsck Design: 5. Kernel Algorithms and Data Structures: Logged File Content Exchanges

Once repair builds a temporary file with a new data structure written into it, it must commit the new changes into the existing file. It is not possible to swap the inumbers of two files, so instead the new metadata must replace the old. This suggests the need for the ability to swap extents, but the existing extent swapping code used by the file defragmenting tool `xfs_fsr` is not sufficient for online repair because:

1.  When the reverse-mapping btree is enabled, the swap code must keep the reverse mapping information up to date with every exchange of mappings. Therefore, it can only exchange one mapping per transaction, and each transaction is independent.
2.  Reverse-mapping is critical for the operation of online fsck, so the old defragmentation code (which swapped entire extent forks in a single operation) is not useful here.
3.  Defragmentation is assumed to occur between two files with identical contents. For this use case, an incomplete exchange will not result in a user-visible change in file contents, even if the operation is interrupted.
4.  Online repair needs to swap the contents of two files that are by definition *not* identical. For directory and xattr repairs, the user-visible contents might be the same, but the contents of individual blocks may be very different.
5.  Old blocks in the file may be cross-linked with another structure and must not reappear if the system goes down mid-repair.

These problems are overcome by creating a new deferred operation and a new type of log intent item to track the progress of an operation to exchange two file ranges. The new exchange operation type chains together the same transactions used by the reverse-mapping extent swap code, but records intermedia progress in the log so that operations can be restarted after a crash. This new functionality is called the file contents exchange (xfs_exchrange) code. The underlying implementation exchanges file fork mappings (xfs_exchmaps). The new log item records the progress of the exchange to ensure that once an exchange begins, it will always run to completion, even there are interruptions. The new `XFS_SB_FEAT_INCOMPAT_EXCHRANGE` incompatible feature flag in the superblock protects these new log item records from being replayed on old kernels.

The proposed patchset is the [file contents exchange](https://git.kernel.org/pub/scm/linux/kernel/git/djwong/xfs-linux.git/log/?h=atomic-file-updates) series.

|  |
|----|
| **Sidebar: Using Log-Incompatible Feature Flags** |
| Starting with XFS v5, the superblock contains a `sb_features_log_incompat` field to indicate that the log contains records that might not readable by all kernels that could mount this filesystem. In short, log incompat features protect the log contents against kernels that will not understand the contents. Unlike the other superblock feature bits, log incompat bits are ephemeral because an empty (clean) log does not need protection. The log cleans itself after its contents have been committed into the filesystem, either as part of an unmount or because the system is otherwise idle. Because upper level code can be working on a transaction at the same time that the log cleans itself, it is necessary for upper level code to communicate to the log when it is going to use a log incompatible feature. The log coordinates access to incompatible features through the use of one `struct rw_semaphore` for each feature. The log cleaning code tries to take this rwsem in exclusive mode to clear the bit; if the lock attempt fails, the feature bit remains set. The code supporting a log incompat feature should create wrapper functions to obtain the log feature and call `xfs_add_incompat_log_feature` to set the feature bits in the primary superblock. The superblock update is performed transactionally, so the wrapper to obtain log assistance must be called just prior to the creation of the transaction that uses the functionality. For a file operation, this step must happen after taking the IOLOCK and the MMAPLOCK, but before allocating the transaction. When the transaction is complete, the `xlog_drop_incompat_feat` function is called to release the feature. The feature bit will not be cleared from the superblock until the log becomes clean. Log-assisted extended attribute updates and file content exchanges bothe use log incompat features and provide convenience wrappers around the functionality. |

## Mechanics of a Logged File Content Exchange

Exchanging contents between file forks is a complex task. The goal is to exchange all file fork mappings between two file fork offset ranges. There are likely to be many extent mappings in each fork, and the edges of the mappings aren't necessarily aligned. Furthermore, there may be other updates that need to happen after the exchange, such as exchanging file sizes, inode flags, or conversion of fork data to local format. This is roughly the format of the new deferred exchange-mapping work item:

```c
struct xfs_exchmaps_intent {
    /* Inodes participating in the operation. */
    struct xfs_inode    *xmi_ip1;
    struct xfs_inode    *xmi_ip2;

    /* File offset range information. */
    xfs_fileoff_t       xmi_startoff1;
    xfs_fileoff_t       xmi_startoff2;
    xfs_filblks_t       xmi_blockcount;

    /* Set these file sizes after the operation, unless negative. */
    xfs_fsize_t         xmi_isize1;
    xfs_fsize_t         xmi_isize2;

    /* XFS_EXCHMAPS_* log operation flags */
    uint64_t            xmi_flags;
};
```

The new log intent item contains enough information to track two logical fork offset ranges: `(inode1, startoff1, blockcount)` and `(inode2, startoff2, blockcount)`. Each step of an exchange operation exchanges the largest file range mapping possible from one file to the other. After each step in the exchange operation, the two startoff fields are incremented and the blockcount field is decremented to reflect the progress made. The flags field captures behavioral parameters such as exchanging attr fork mappings instead of the data fork and other work to be done after the exchange. The two isize fields are used to exchange the file sizes at the end of the operation if the file data fork is the target of the operation.

When the exchange is initiated, the sequence of operations is as follows:

1.  Create a deferred work item for the file mapping exchange. At the start, it should contain the entirety of the file block ranges to be exchanged.
2.  Call `xfs_defer_finish` to process the exchange. This is encapsulated in `xrep_tempexch_contents` for scrub operations. This will log an extent swap intent item to the transaction for the deferred mapping exchange work item.
3.  Until `xmi_blockcount` of the deferred mapping exchange work item is zero,
    1.  Read the block maps of both file ranges starting at `xmi_startoff1` and `xmi_startoff2`, respectively, and compute the longest extent that can be exchanged in a single step. This is the minimum of the two `br_blockcount` s in the mappings. Keep advancing through the file forks until at least one of the mappings contains written blocks. Mutual holes, unwritten extents, and extent mappings to the same physical space are not exchanged.

        For the next few steps, this document will refer to the mapping that came from file 1 as "map1", and the mapping that came from file 2 as "map2".

    2.  Create a deferred block mapping update to unmap map1 from file 1.

    3.  Create a deferred block mapping update to unmap map2 from file 2.

    4.  Create a deferred block mapping update to map map1 into file 2.

    5.  Create a deferred block mapping update to map map2 into file 1.

    6.  Log the block, quota, and extent count updates for both files.

    7.  Extend the ondisk size of either file if necessary.

    8.  Log a mapping exchange done log item for th mapping exchange intent log item that was read at the start of step 3.

    9.  Compute the amount of file range that has just been covered. This quantity is `(map1.br_startoff + map1.br_blockcount - xmi_startoff1)`, because step 3a could have skipped holes.

    10. Increase the starting offsets of `xmi_startoff1` and `xmi_startoff2` by the number of blocks computed in the previous step, and decrease `xmi_blockcount` by the same quantity. This advances the cursor.

    11. Log a new mapping exchange intent log item reflecting the advanced state of the work item.

    12. Return the proper error code (EAGAIN) to the deferred operation manager to inform it that there is more work to be done. The operation manager completes the deferred work in steps 3b-3e before moving back to the start of step 3.
4.  Perform any post-processing. This will be discussed in more detail in subsequent sections.

If the filesystem goes down in the middle of an operation, log recovery will find the most recent unfinished mapping exchange log intent item and restart from there. This is how atomic file mapping exchanges guarantees that an outside observer will either see the old broken structure or the new one, and never a mismash of both.

## Preparation for File Content Exchanges

There are a few things that need to be taken care of before initiating an atomic file mapping exchange operation. First, regular files require the page cache to be flushed to disk before the operation begins, and directio writes to be quiesced. Like any filesystem operation, file mapping exchanges must determine the maximum amount of disk space and quota that can be consumed on behalf of both files in the operation, and reserve that quantity of resources to avoid an unrecoverable out of space failure once it starts dirtying metadata. The preparation step scans the ranges of both files to estimate:

- Data device blocks needed to handle the repeated updates to the fork mappings.
- Change in data and realtime block counts for both files.
- Increase in quota usage for both files, if the two files do not share the same set of quota ids.
- The number of extent mappings that will be added to each file.
- Whether or not there are partially written realtime extents. User programs must never be able to access a realtime file extent that maps to different extents on the realtime volume, which could happen if the operation fails to run to completion.

The need for precise estimation increases the run time of the exchange operation, but it is very important to maintain correct accounting. The filesystem must not run completely out of free space, nor can the mapping exchange ever add more extent mappings to a fork than it can support. Regular users are required to abide the quota limits, though metadata repairs may exceed quota to resolve inconsistent metadata elsewhere.

## Special Features for Exchanging Metadata File Contents

Extended attributes, symbolic links, and directories can set the fork format to "local" and treat the fork as a literal area for data storage. Metadata repairs must take extra steps to support these cases:

- If both forks are in local format and the fork areas are large enough, the exchange is performed by copying the incore fork contents, logging both forks, and committing. The atomic file mapping exchange mechanism is not necessary, since this can be done with a single transaction.
- If both forks map blocks, then the regular atomic file mapping exchange is used.
- Otherwise, only one fork is in local format. The contents of the local format fork are converted to a block to perform the exchange. The conversion to block format must be done in the same transaction that logs the initial mapping exchange intent log item. The regular atomic mapping exchange is used to exchange the metadata file mappings. Special flags are set on the exchange operation so that the transaction can be rolled one more time to convert the second file's fork back to local format so that the second file will be ready to go as soon as the ILOCK is dropped.

Extended attributes and directories stamp the owning inode into every block, but the buffer verifiers do not actually check the inode number! Although there is no verification, it is still important to maintain referential integrity, so prior to performing the mapping exchange, online repair builds every block in the new data structure with the owner field of the file being repaired.

After a successful exchange operation, the repair operation must reap the old fork blocks by processing each fork mapping through the standard [file extent reaping](reaping-old-metadata-blocks.md) mechanism that is done post-repair. If the filesystem should go down during the reap part of the repair, the iunlink processing at the end of recovery will free both the temporary file and whatever blocks were not reaped. However, this iunlink processing omits the cross-link detection of online repair, and is not completely foolproof.

## Exchanging Temporary File Contents

To repair a metadata file, online repair proceeds as follows:

1.  Create a temporary repair file.
2.  Use the staging data to write out new contents into the temporary repair file. The same fork must be written to as is being repaired.
3.  Commit the scrub transaction, since the exchange resource estimation step must be completed before transaction reservations are made.
4.  Call `xrep_tempexch_trans_alloc` to allocate a new scrub transaction with the appropriate resource reservations, locks, and fill out a `struct xfs_exchmaps_req` with the details of the exchange operation.
5.  Call `xrep_tempexch_contents` to exchange the contents.
6.  Commit the transaction to complete the repair.

### Case Study: Repairing the Realtime Summary File

In the "realtime" section of an XFS filesystem, free space is tracked via a bitmap, similar to Unix FFS. Each bit in the bitmap represents one realtime extent, which is a multiple of the filesystem block size between 4KiB and 1GiB in size. The realtime summary file indexes the number of free extents of a given size to the offset of the block within the realtime free space bitmap where those free extents begin. In other words, the summary file helps the allocator find free extents by length, similar to what the free space by count (cntbt) btree does for the data section.

The summary file itself is a flat file (with no block headers or checksums!) partitioned into `log2(total rt extents)` sections containing enough 32-bit counters to match the number of blocks in the rt bitmap. Each counter records the number of free extents that start in that bitmap block and can satisfy a power-of-two allocation request.

To check the summary file against the bitmap:

1.  Take the ILOCK of both the realtime bitmap and summary files.
2.  For each free space extent recorded in the bitmap:
    1.  Compute the position in the summary file that contains a counter that represents this free extent.
    2.  Read the counter from the xfile.
    3.  Increment it, and write it back to the xfile.
3.  Compare the contents of the xfile against the ondisk file.

To repair the summary file, write the xfile contents into the temporary file and use atomic mapping exchange to commit the new contents. The temporary file is then reaped.

The proposed patchset is the [realtime summary repair](https://git.kernel.org/pub/scm/linux/kernel/git/djwong/xfs-linux.git/log/?h=repair-rtsummary) series.

### Case Study: Salvaging Extended Attributes

In XFS, extended attributes are implemented as a namespaced name-value store. Values are limited in size to 64KiB, but there is no limit in the number of names. The attribute fork is unpartitioned, which means that the root of the attribute structure is always in logical block zero, but attribute leaf blocks, dabtree index blocks, and remote value blocks are intermixed. Attribute leaf blocks contain variable-sized records that associate user-provided names with the user-provided values. Values larger than a block are allocated separate extents and written there. If the leaf information expands beyond a single block, a directory/attribute btree (`dabtree`) is created to map hashes of attribute names to entries for fast lookup.

Salvaging extended attributes is done as follows:

1.  Walk the attr fork mappings of the file being repaired to find the attribute leaf blocks. When one is found,
    1.  Walk the attr leaf block to find candidate keys. When one is found,
        1.  Check the name for problems, and ignore the name if there are.
        2.  Retrieve the value. If that succeeds, add the name and value to the staging xfarray and xfblob.
2.  If the memory usage of the xfarray and xfblob exceed a certain amount of memory or there are no more attr fork blocks to examine, unlock the file and add the staged extended attributes to the temporary file.
3.  Use atomic file mapping exchange to exchange the new and old extended attribute structures. The old attribute blocks are now attached to the temporary file.
4.  Reap the temporary file.

The proposed patchset is the [extended attribute repair](https://git.kernel.org/pub/scm/linux/kernel/git/djwong/xfs-linux.git/log/?h=repair-xattrs) series.
