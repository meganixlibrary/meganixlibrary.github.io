---
title: "XFS Online Fsck Design: 5. Kernel Algorithms and Data Structures: Bulk Loading of Ondisk B+Trees"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/filesystems/xfs/xfs-online-fsck-design.html#bulk-loading-of-ondisk-b-trees"
license: "GPL-2.0-only"
part_of: "filesystems/xfs/xfs-online-fsck-design/5-kernel-algorithms-and-data-structures.md"
---

# XFS Online Fsck Design: 5. Kernel Algorithms and Data Structures: Bulk Loading of Ondisk B+Trees

As mentioned previously, early iterations of online repair built new btree structures by creating a new btree and adding observations individually. Loading a btree one record at a time had a slight advantage of not requiring the incore records to be sorted prior to commit, but was very slow and leaked blocks if the system went down during a repair. Loading records one at a time also meant that repair could not control the loading factor of the blocks in the new btree.

Fortunately, the venerable `xfs_repair` tool had a more efficient means for rebuilding a btree index from a collection of records -- bulk btree loading. This was implemented rather inefficiently code-wise, since `xfs_repair` had separate copy-pasted implementations for each btree type.

To prepare for online fsck, each of the four bulk loaders were studied, notes were taken, and the four were refactored into a single generic btree bulk loading mechanism. Those notes in turn have been refreshed and are presented below.

## Geometry Computation

The zeroth step of bulk loading is to assemble the entire record set that will be stored in the new btree, and sort the records. Next, call `xfs_btree_bload_compute_geometry` to compute the shape of the btree from the record set, the type of btree, and any load factor preferences. This information is required for resource reservation.

First, the geometry computation computes the minimum and maximum records that will fit in a leaf block from the size of a btree block and the size of the block header. Roughly speaking, the maximum number of records is:

```
maxrecs = (block_size - header_size) / record_size
```

The XFS design specifies that btree blocks should be merged when possible, which means the minimum number of records is half of maxrecs:

```
minrecs = maxrecs / 2
```

The next variable to determine is the desired loading factor. This must be at least minrecs and no more than maxrecs. Choosing minrecs is undesirable because it wastes half the block. Choosing maxrecs is also undesirable because adding a single record to each newly rebuilt leaf block will cause a tree split, which causes a noticeable drop in performance immediately afterwards. The default loading factor was chosen to be 75% of maxrecs, which provides a reasonably compact structure without any immediate split penalties:

```
default_load_factor = (maxrecs + minrecs) / 2
```

If space is tight, the loading factor will be set to maxrecs to try to avoid running out of space:

```
leaf_load_factor = enough space ? default_load_factor : maxrecs
```

Load factor is computed for btree node blocks using the combined size of the btree key and pointer as the record size:

```
maxrecs = (block_size - header_size) / (key_size + ptr_size)
minrecs = maxrecs / 2
node_load_factor = enough space ? default_load_factor : maxrecs
```

Once that's done, the number of leaf blocks required to store the record set can be computed as:

```
leaf_blocks = ceil(record_count / leaf_load_factor)
```

The number of node blocks needed to point to the next level down in the tree is computed as:

```
n_blocks = (n == 0 ? leaf_blocks : node_blocks[n])
node_blocks[n + 1] = ceil(n_blocks / node_load_factor)
```

The entire computation is performed recursively until the current level only needs one block. The resulting geometry is as follows:

- For AG-rooted btrees, this level is the root level, so the height of the new tree is `level + 1` and the space needed is the summation of the number of blocks on each level.
- For inode-rooted btrees where the records in the top level do not fit in the inode fork area, the height is `level + 2`, the space needed is the summation of the number of blocks on each level, and the inode fork points to the root block.
- For inode-rooted btrees where the records in the top level can be stored in the inode fork area, then the root block can be stored in the inode, the height is `level + 1`, and the space needed is one less than the summation of the number of blocks on each level. This only becomes relevant when non-bmap btrees gain the ability to root in an inode, which is a future patchset and only included here for completeness.

## Reserving New B+Tree Blocks

Once repair knows the number of blocks needed for the new btree, it allocates those blocks using the free space information. Each reserved extent is tracked separately by the btree builder state data. To improve crash resilience, the reservation code also logs an Extent Freeing Intent (EFI) item in the same transaction as each space allocation and attaches its in-memory `struct xfs_extent_free_item` object to the space reservation. If the system goes down, log recovery will use the unfinished EFIs to free the unused space, the free space, leaving the filesystem unchanged.

Each time the btree builder claims a block for the btree from a reserved extent, it updates the in-memory reservation to reflect the claimed space. Block reservation tries to allocate as much contiguous space as possible to reduce the number of EFIs in play.

While repair is writing these new btree blocks, the EFIs created for the space reservations pin the tail of the ondisk log. It's possible that other parts of the system will remain busy and push the head of the log towards the pinned tail. To avoid livelocking the filesystem, the EFIs must not pin the tail of the log for too long. To alleviate this problem, the dynamic relogging capability of the deferred ops mechanism is reused here to commit a transaction at the log head containing an EFD for the old EFI and new EFI at the head. This enables the log to release the old EFI to keep the log moving forwards.

EFIs have a role to play during the commit and reaping phases; please see the next section and the section about [reaping](reaping-old-metadata-blocks.md) for more details.

Proposed patchsets are the [bitmap rework](https://git.kernel.org/pub/scm/linux/kernel/git/djwong/xfs-linux.git/log/?h=repair-bitmap-rework) and the [preparation for bulk loading btrees](https://git.kernel.org/pub/scm/linux/kernel/git/djwong/xfs-linux.git/log/?h=repair-prep-for-bulk-loading).

## Writing the New Tree

This part is pretty simple -- the btree builder (`xfs_btree_bulkload`) claims a block from the reserved list, writes the new btree block header, fills the rest of the block with records, and adds the new leaf block to a list of written blocks:

```
┌────┐
│leaf│
│RRR │
└────┘
```

Sibling pointers are set every time a new block is added to the level:

```
┌────┐ ┌────┐ ┌────┐ ┌────┐
│leaf│→│leaf│→│leaf│→│leaf│
│RRR │←│RRR │←│RRR │←│RRR │
└────┘ └────┘ └────┘ └────┘
```

When it finishes writing the record leaf blocks, it moves on to the node blocks To fill a node block, it walks each block in the next level down in the tree to compute the relevant keys and write them into the parent node:

```
┌────┐       ┌────┐
│node│──────→│node│
│PP  │←──────│PP  │
└────┘       └────┘
↙   ↘         ↙   ↘
┌────┐ ┌────┐ ┌────┐ ┌────┐
│leaf│→│leaf│→│leaf│→│leaf│
│RRR │←│RRR │←│RRR │←│RRR │
└────┘ └────┘ └────┘ └────┘
```

When it reaches the root level, it is ready to commit the new btree!:

```
┌─────────┐
│  root   │
│   PP    │
└─────────┘
↙         ↘
┌────┐       ┌────┐
│node│──────→│node│
│PP  │←──────│PP  │
└────┘       └────┘
↙   ↘         ↙   ↘
┌────┐ ┌────┐ ┌────┐ ┌────┐
│leaf│→│leaf│→│leaf│→│leaf│
│RRR │←│RRR │←│RRR │←│RRR │
└────┘ └────┘ └────┘ └────┘
```

The first step to commit the new btree is to persist the btree blocks to disk synchronously. This is a little complicated because a new btree block could have been freed in the recent past, so the builder must use `xfs_buf_delwri_queue_here` to remove the (stale) buffer from the AIL list before it can write the new blocks to disk. Blocks are queued for IO using a delwri list and written in one large batch with `xfs_buf_delwri_submit`.

Once the new blocks have been persisted to disk, control returns to the individual repair function that called the bulk loader. The repair function must log the location of the new root in a transaction, clean up the space reservations that were made for the new btree, and reap the old metadata blocks:

1.  Commit the location of the new btree root.
2.  For each incore reservation:
    1.  Log Extent Freeing Done (EFD) items for all the space that was consumed by the btree builder. The new EFDs must point to the EFIs attached to the reservation to prevent log recovery from freeing the new blocks.
    2.  For unclaimed portions of incore reservations, create a regular deferred extent free work item to be free the unused space later in the transaction chain.
    3.  The EFDs and EFIs logged in steps 2a and 2b must not overrun the reservation of the committing transaction. If the btree loading code suspects this might be about to happen, it must call `xrep_defer_finish` to clear out the deferred work and obtain a fresh transaction.
3.  Clear out the deferred work a second time to finish the commit and clean the repair transaction.

The transaction rolling in steps 2c and 3 represent a weakness in the repair algorithm, because a log flush and a crash before the end of the reap step can result in space leaking. Online repair functions minimize the chances of this occurring by using very large transactions, which each can accommodate many thousands of block freeing instructions. Repair moves on to reaping the old blocks, which will be presented in a subsequent [section](reaping-old-metadata-blocks.md) after a few case studies of bulk loading.

### Case Study: Rebuilding the Inode Index

The high level process to rebuild the inode index btree is:

1.  Walk the reverse mapping records to generate `struct xfs_inobt_rec` records from the inode chunk information and a bitmap of the old inode btree blocks.
2.  Append the records to an xfarray in inode order.
3.  Use the `xfs_btree_bload_compute_geometry` function to compute the number of blocks needed for the inode btree. If the free space inode btree is enabled, call it again to estimate the geometry of the finobt.
4.  Allocate the number of blocks computed in the previous step.
5.  Use `xfs_btree_bload` to write the xfarray records to btree blocks and generate the internal node blocks. If the free space inode btree is enabled, call it again to load the finobt.
6.  Commit the location of the new btree root block(s) to the AGI.
7.  Reap the old btree blocks using the bitmap created in step 1.

Details are as follows.

The inode btree maps inumbers to the ondisk location of the associated inode records, which means that the inode btrees can be rebuilt from the reverse mapping information. Reverse mapping records with an owner of `XFS_RMAP_OWN_INOBT` marks the location of the old inode btree blocks. Each reverse mapping record with an owner of `XFS_RMAP_OWN_INODES` marks the location of at least one inode cluster buffer. A cluster is the smallest number of ondisk inodes that can be allocated or freed in a single transaction; it is never smaller than 1 fs block or 4 inodes.

For the space represented by each inode cluster, ensure that there are no records in the free space btrees nor any records in the reference count btree. If there are, the space metadata inconsistencies are reason enough to abort the operation. Otherwise, read each cluster buffer to check that its contents appear to be ondisk inodes and to decide if the file is allocated (`xfs_dinode.i_mode != 0`) or free (`xfs_dinode.i_mode == 0`). Accumulate the results of successive inode cluster buffer reads until there is enough information to fill a single inode chunk record, which is 64 consecutive numbers in the inumber keyspace. If the chunk is sparse, the chunk record may include holes.

Once the repair function accumulates one chunk's worth of data, it calls `xfarray_append` to add the inode btree record to the xfarray. This xfarray is walked twice during the btree creation step -- once to populate the inode btree with all inode chunk records, and a second time to populate the free inode btree with records for chunks that have free non-sparse inodes. The number of records for the inode btree is the number of xfarray records, but the record count for the free inode btree has to be computed as inode chunk records are stored in the xfarray.

The proposed patchset is the [AG btree repair](https://git.kernel.org/pub/scm/linux/kernel/git/djwong/xfs-linux.git/log/?h=repair-ag-btrees) series.

### Case Study: Rebuilding the Space Reference Counts

Reverse mapping records are used to rebuild the reference count information. Reference counts are required for correct operation of copy on write for shared file data. Imagine the reverse mapping entries as rectangles representing extents of physical blocks, and that the rectangles can be laid down to allow them to overlap each other. From the diagram below, it is apparent that a reference count record must start or end wherever the height of the stack changes. In other words, the record emission stimulus is level-triggered:

```
█    ███
██      █████ ████   ███        ██████
██   ████     ███████████ ████     █████████
████████████████████████████████ ███████████
^ ^  ^^ ^^    ^ ^^ ^^^  ^^^^  ^ ^^ ^  ^     ^
2 1  23 21    3 43 234  2123  1 01 2  3     0
```

The ondisk reference count btree does not store the refcount == 0 cases because the free space btree already records which blocks are free. Extents being used to stage copy-on-write operations should be the only records with refcount == 1. Single-owner file blocks aren't recorded in either the free space or the reference count btrees.

The high level process to rebuild the reference count btree is:

1.  Walk the reverse mapping records to generate `struct xfs_refcount_irec` records for any space having more than one reverse mapping and add them to the xfarray. Any records owned by `XFS_RMAP_OWN_COW` are also added to the xfarray because these are extents allocated to stage a copy on write operation and are tracked in the refcount btree.

    Use any records owned by `XFS_RMAP_OWN_REFC` to create a bitmap of old refcount btree blocks.

2.  Sort the records in physical extent order, putting the CoW staging extents at the end of the xfarray. This matches the sorting order of records in the refcount btree.

3.  Use the `xfs_btree_bload_compute_geometry` function to compute the number of blocks needed for the new tree.

4.  Allocate the number of blocks computed in the previous step.

5.  Use `xfs_btree_bload` to write the xfarray records to btree blocks and generate the internal node blocks.

6.  Commit the location of new btree root block to the AGF.

7.  Reap the old btree blocks using the bitmap created in step 1.

Details are as follows; the same algorithm is used by `xfs_repair` to generate refcount information from reverse mapping records.

- Until the reverse mapping btree runs out of records:
  - Retrieve the next record from the btree and put it in a bag.
  - Collect all records with the same starting block from the btree and put them in the bag.
  - While the bag isn't empty:
    - Among the mappings in the bag, compute the lowest block number where the reference count changes. This position will be either the starting block number of the next unprocessed reverse mapping or the next block after the shortest mapping in the bag.
    - Remove all mappings from the bag that end at this position.
    - Collect all reverse mappings that start at this position from the btree and put them in the bag.
    - If the size of the bag changed and is greater than one, create a new refcount record associating the block number range that we just walked to the size of the bag.

The bag-like structure in this case is a type 2 xfarray as discussed in the [xfarray access patterns](pageable-kernel-memory.md#array-access-patterns) section. Reverse mappings are added to the bag using `xfarray_store_anywhere` and removed via `xfarray_unset`. Bag members are examined through `xfarray_iter` loops.

The proposed patchset is the [AG btree repair](https://git.kernel.org/pub/scm/linux/kernel/git/djwong/xfs-linux.git/log/?h=repair-ag-btrees) series.

### Case Study: Rebuilding File Fork Mapping Indices

The high level process to rebuild a data/attr fork mapping btree is:

1.  Walk the reverse mapping records to generate `struct xfs_bmbt_rec` records from the reverse mapping records for that inode and fork. Append these records to an xfarray. Compute the bitmap of the old bmap btree blocks from the `BMBT_BLOCK` records.
2.  Use the `xfs_btree_bload_compute_geometry` function to compute the number of blocks needed for the new tree.
3.  Sort the records in file offset order.
4.  If the extent records would fit in the inode fork immediate area, commit the records to that immediate area and skip to step 8.
5.  Allocate the number of blocks computed in the previous step.
6.  Use `xfs_btree_bload` to write the xfarray records to btree blocks and generate the internal node blocks.
7.  Commit the new btree root block to the inode fork immediate area.
8.  Reap the old btree blocks using the bitmap created in step 1.

There are some complications here: First, it's possible to move the fork offset to adjust the sizes of the immediate areas if the data and attr forks are not both in BMBT format. Second, if there are sufficiently few fork mappings, it may be possible to use EXTENTS format instead of BMBT, which may require a conversion. Third, the incore extent map must be reloaded carefully to avoid disturbing any delayed allocation extents.

The proposed patchset is the [file mapping repair](https://git.kernel.org/pub/scm/linux/kernel/git/djwong/xfs-linux.git/log/?h=repair-file-mappings) series.
