---
title: "XFS Online Fsck Design: 5. Kernel Algorithms and Data Structures: Reaping Old Metadata Blocks"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/filesystems/xfs/xfs-online-fsck-design.html#reaping-old-metadata-blocks"
license: "GPL-2.0-only"
part_of: "filesystems/xfs/xfs-online-fsck-design/5-kernel-algorithms-and-data-structures.md"
---

# XFS Online Fsck Design: 5. Kernel Algorithms and Data Structures: Reaping Old Metadata Blocks

Whenever online fsck builds a new data structure to replace one that is suspect, there is a question of how to find and dispose of the blocks that belonged to the old structure. The laziest method of course is not to deal with them at all, but this slowly leads to service degradations as space leaks out of the filesystem. Hopefully, someone will schedule a rebuild of the free space information to plug all those leaks. Offline repair rebuilds all space metadata after recording the usage of the files and directories that it decides not to clear, hence it can build new structures in the discovered free space and avoid the question of reaping.

As part of a repair, online fsck relies heavily on the reverse mapping records to find space that is owned by the corresponding rmap owner yet truly free. Cross referencing rmap records with other rmap records is necessary because there may be other data structures that also think they own some of those blocks (e.g. crosslinked trees). Permitting the block allocator to hand them out again will not push the system towards consistency.

For space metadata, the process of finding extents to dispose of generally follows this format:

1.  Create a bitmap of space used by data structures that must be preserved. The space reservations used to create the new metadata can be used here if the same rmap owner code is used to denote all of the objects being rebuilt.
2.  Survey the reverse mapping data to create a bitmap of space owned by the same `XFS_RMAP_OWN_*` number for the metadata that is being preserved.
3.  Use the bitmap disunion operator to subtract (1) from (2). The remaining set bits represent candidate extents that could be freed. The process moves on to step 4 below.

Repairs for file-based metadata such as extended attributes, directories, symbolic links, quota files and realtime bitmaps are performed by building a new structure attached to a temporary file and exchanging all mappings in the file forks. Afterward, the mappings in the old file fork are the candidate blocks for disposal.

The process for disposing of old extents is as follows:

4.  For each candidate extent, count the number of reverse mapping records for the first block in that extent that do not have the same rmap owner for the data structure being repaired.
    - If zero, the block has a single owner and can be freed.
    - If not, the block is part of a crosslinked structure and must not be freed.
5.  Starting with the next block in the extent, figure out how many more blocks have the same zero/nonzero other owner status as that first block.
6.  If the region is crosslinked, delete the reverse mapping entry for the structure being repaired and move on to the next region.
7.  If the region is to be freed, mark any corresponding buffers in the buffer cache as stale to prevent log writeback.
8.  Free the region and move on.

However, there is one complication to this procedure. Transactions are of finite size, so the reaping process must be careful to roll the transactions to avoid overruns. Overruns come from two sources:

1.  EFIs logged on behalf of space that is no longer occupied
2.  Log items for buffer invalidations

This is also a window in which a crash during the reaping process can leak blocks. As stated earlier, online repair functions use very large transactions to minimize the chances of this occurring.

The proposed patchset is the [preparation for bulk loading btrees](https://git.kernel.org/pub/scm/linux/kernel/git/djwong/xfs-linux.git/log/?h=repair-prep-for-bulk-loading) series.

## Case Study: Reaping After a Regular Btree Repair

Old reference count and inode btrees are the easiest to reap because they have rmap records with special owner codes: `XFS_RMAP_OWN_REFC` for the refcount btree, and `XFS_RMAP_OWN_INOBT` for the inode and free inode btrees. Creating a list of extents to reap the old btree blocks is quite simple, conceptually:

1.  Lock the relevant AGI/AGF header buffers to prevent allocation and frees.
2.  For each reverse mapping record with an rmap owner corresponding to the metadata structure being rebuilt, set the corresponding range in a bitmap.
3.  Walk the current data structures that have the same rmap owner. For each block visited, clear that range in the above bitmap.
4.  Each set bit in the bitmap represents a block that could be a block from the old data structures and hence is a candidate for reaping. In other words, `(rmap_records_owned_by & ~blocks_reachable_by_walk)` are the blocks that might be freeable.

If it is possible to maintain the AGF lock throughout the repair (which is the common case), then step 2 can be performed at the same time as the reverse mapping record walk that creates the records for the new btree.

## Case Study: Rebuilding the Free Space Indices

The high level process to rebuild the free space indices is:

1.  Walk the reverse mapping records to generate `struct xfs_alloc_rec_incore` records from the gaps in the reverse mapping btree.
2.  Append the records to an xfarray.
3.  Use the `xfs_btree_bload_compute_geometry` function to compute the number of blocks needed for each new tree.
4.  Allocate the number of blocks computed in the previous step from the free space information collected.
5.  Use `xfs_btree_bload` to write the xfarray records to btree blocks and generate the internal node blocks for the free space by length index. Call it again for the free space by block number index.
6.  Commit the locations of the new btree root blocks to the AGF.
7.  Reap the old btree blocks by looking for space that is not recorded by the reverse mapping btree, the new free space btrees, or the AGFL.

Repairing the free space btrees has three key complications over a regular btree repair:

First, free space is not explicitly tracked in the reverse mapping records. Hence, the new free space records must be inferred from gaps in the physical space component of the keyspace of the reverse mapping btree.

Second, free space repairs cannot use the common btree reservation code because new blocks are reserved out of the free space btrees. This is impossible when repairing the free space btrees themselves. However, repair holds the AGF buffer lock for the duration of the free space index reconstruction, so it can use the collected free space information to supply the blocks for the new free space btrees. It is not necessary to back each reserved extent with an EFI because the new free space btrees are constructed in what the ondisk filesystem thinks is unowned space. However, if reserving blocks for the new btrees from the collected free space information changes the number of free space records, repair must re-estimate the new free space btree geometry with the new record count until the reservation is sufficient. As part of committing the new btrees, repair must ensure that reverse mappings are created for the reserved blocks and that unused reserved blocks are inserted into the free space btrees. Deferrred rmap and freeing operations are used to ensure that this transition is atomic, similar to the other btree repair functions.

Third, finding the blocks to reap after the repair is not overly straightforward. Blocks for the free space btrees and the reverse mapping btrees are supplied by the AGFL. Blocks put onto the AGFL have reverse mapping records with the owner `XFS_RMAP_OWN_AG`. This ownership is retained when blocks move from the AGFL into the free space btrees or the reverse mapping btrees. When repair walks reverse mapping records to synthesize free space records, it creates a bitmap (`ag_owner_bitmap`) of all the space claimed by `XFS_RMAP_OWN_AG` records. The repair context maintains a second bitmap corresponding to the rmap btree blocks and the AGFL blocks (`rmap_agfl_bitmap`). When the walk is complete, the bitmap disunion operation `(ag_owner_bitmap & ~rmap_agfl_bitmap)` computes the extents that are used by the old free space btrees. These blocks can then be reaped using the methods outlined above.

The proposed patchset is the [AG btree repair](https://git.kernel.org/pub/scm/linux/kernel/git/djwong/xfs-linux.git/log/?h=repair-ag-btrees) series.

## Case Study: Reaping After Repairing Reverse Mapping Btrees

Old reverse mapping btrees are less difficult to reap after a repair. As mentioned in the previous section, blocks on the AGFL, the two free space btree blocks, and the reverse mapping btree blocks all have reverse mapping records with `XFS_RMAP_OWN_AG` as the owner. The full process of gathering reverse mapping records and building a new btree are described in the case study of [live rebuilds of rmap data](full-filesystem-scans.md#case-study-rebuilding-reverse-mapping-records), but a crucial point from that discussion is that the new rmap btree will not contain any records for the old rmap btree, nor will the old btree blocks be tracked in the free space btrees. The list of candidate reaping blocks is computed by setting the bits corresponding to the gaps in the new rmap btree records, and then clearing the bits corresponding to extents in the free space btrees and the current AGFL blocks. The result `(new_rmapbt_gaps & ~(agfl | bnobt_records))` are reaped using the methods outlined above.

The rest of the process of rebuildng the reverse mapping btree is discussed in a separate [case study](full-filesystem-scans.md#case-study-rebuilding-reverse-mapping-records).

The proposed patchset is the [AG btree repair](https://git.kernel.org/pub/scm/linux/kernel/git/djwong/xfs-linux.git/log/?h=repair-ag-btrees) series.

## Case Study: Rebuilding the AGFL

The allocation group free block list (AGFL) is repaired as follows:

1.  Create a bitmap for all the space that the reverse mapping data claims is owned by `XFS_RMAP_OWN_AG`.
2.  Subtract the space used by the two free space btrees and the rmap btree.
3.  Subtract any space that the reverse mapping data claims is owned by any other owner, to avoid re-adding crosslinked blocks to the AGFL.
4.  Once the AGFL is full, reap any blocks leftover.
5.  The next operation to fix the freelist will right-size the list.

See [fs/xfs/scrub/agheader_repair.c](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/xfs/scrub/agheader_repair.c) for more details.
