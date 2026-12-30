---
title: "XFS Online Fsck Design: 5. Kernel Algorithms and Data Structures: Fixing Directories"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/filesystems/xfs/xfs-online-fsck-design.html#fixing-directories"
license: "GPL-2.0-only"
part_of: "filesystems/xfs/xfs-online-fsck-design/5-kernel-algorithms-and-data-structures.md"
---

# XFS Online Fsck Design: 5. Kernel Algorithms and Data Structures: Fixing Directories

Fixing directories is difficult with currently available filesystem features, since directory entries are not redundant. The offline repair tool scans all inodes to find files with nonzero link count, and then it scans all directories to establish parentage of those linked files. Damaged files and directories are zapped, and files with no parent are moved to the `/lost+found` directory. It does not try to salvage anything.

The best that online repair can do at this time is to read directory data blocks and salvage any dirents that look plausible, correct link counts, and move orphans back into the directory tree. The salvage process is discussed in the case study at the end of this section. The [file link count fsck](full-filesystem-scans.md#case-study-file-link-count-checking) code takes care of fixing link counts and moving orphans to the `/lost+found` directory.

## Case Study: Salvaging Directories

Unlike extended attributes, directory blocks are all the same size, so salvaging directories is straightforward:

1.  Find the parent of the directory. If the dotdot entry is not unreadable, try to confirm that the alleged parent has a child entry pointing back to the directory being repaired. Otherwise, walk the filesystem to find it.
2.  Walk the first partition of data fork of the directory to find the directory entry data blocks. When one is found,
    1.  Walk the directory data block to find candidate entries. When an entry is found:
        1.  Check the name for problems, and ignore the name if there are.
        2.  Retrieve the inumber and grab the inode. If that succeeds, add the name, inode number, and file type to the staging xfarray and xblob.
3.  If the memory usage of the xfarray and xfblob exceed a certain amount of memory or there are no more directory data blocks to examine, unlock the directory and add the staged dirents into the temporary directory. Truncate the staging files.
4.  Use atomic file mapping exchange to exchange the new and old directory structures. The old directory blocks are now attached to the temporary file.
5.  Reap the temporary file.

**Future Work Question**: Should repair revalidate the dentry cache when rebuilding a directory?

*Answer*: Yes, it should.

In theory it is necessary to scan all dentry cache entries for a directory to ensure that one of the following apply:

1.  The cached dentry reflects an ondisk dirent in the new directory.
2.  The cached dentry no longer has a corresponding ondisk dirent in the new directory and the dentry can be purged from the cache.
3.  The cached dentry no longer has an ondisk dirent but the dentry cannot be purged. This is the problem case.

Unfortunately, the current dentry cache design doesn't provide a means to walk every child dentry of a specific directory, which makes this a hard problem. There is no known solution.

The proposed patchset is the [directory repair](https://git.kernel.org/pub/scm/linux/kernel/git/djwong/xfs-linux.git/log/?h=repair-dirs) series.

## Parent Pointers

A parent pointer is a piece of file metadata that enables a user to locate the file's parent directory without having to traverse the directory tree from the root. Without them, reconstruction of directory trees is hindered in much the same way that the historic lack of reverse space mapping information once hindered reconstruction of filesystem space metadata. The parent pointer feature, however, makes total directory reconstruction possible.

XFS parent pointers contain the information needed to identify the corresponding directory entry in the parent directory. In other words, child files use extended attributes to store pointers to parents in the form `(dirent_name) → (parent_inum, parent_gen)`. The directory checking process can be strengthened to ensure that the target of each dirent also contains a parent pointer pointing back to the dirent. Likewise, each parent pointer can be checked by ensuring that the target of each parent pointer is a directory and that it contains a dirent matching the parent pointer. Both online and offline repair can use this strategy.

|  |
|----|
| **Historical Sidebar**: |
| Directory parent pointers were first proposed as an XFS feature more than a decade ago by SGI. Each link from a parent directory to a child file is mirrored with an extended attribute in the child that could be used to identify the parent directory. Unfortunately, this early implementation had major shortcomings and was never merged into Linux XFS: 1. The XFS codebase of the late 2000s did not have the infrastructure to enforce strong referential integrity in the directory tree. It did not guarantee that a change in a forward link would always be followed up with the corresponding change to the reverse links. 2. Referential integrity was not integrated into offline repair. Checking and repairs were performed on mounted filesystems without taking any kernel or inode locks to coordinate access. It is not clear how this actually worked properly. 3. The extended attribute did not record the name of the directory entry in the parent, so the SGI parent pointer implementation cannot be used to reconnect the directory tree. 4. Extended attribute forks only support 65,536 extents, which means that parent pointer attribute creation is likely to fail at some point before the maximum file link count is achieved. The original parent pointer design was too unstable for something like a file system repair to depend on. Allison Henderson, Chandan Babu, and Catherine Hoang are working on a second implementation that solves all shortcomings of the first. During 2022, Allison introduced log intent items to track physical manipulations of the extended attribute structures. This solves the referential integrity problem by making it possible to commit a dirent update and a parent pointer update in the same transaction. Chandan increased the maximum extent counts of both data and attribute forks, thereby ensuring that the extended attribute structure can grow to handle the maximum hardlink count of any file. For this second effort, the ondisk parent pointer format as originally proposed was `(parent_inum, parent_gen, dirent_pos) → (dirent_name)`. The format was changed during development to eliminate the requirement of repair tools needing to ensure that the `dirent_pos` field always matched when reconstructing a directory. There were a few other ways to have solved that problem: 1. The field could be designated advisory, since the other three values are sufficient to find the entry in the parent. However, this makes indexed key lookup impossible while repairs are ongoing. 2. We could allow creating directory entries at specified offsets, which solves the referential integrity problem but runs the risk that dirent creation will fail due to conflicts with the free space in the directory. These conflicts could be resolved by appending the directory entry and amending the xattr code to support updating an xattr key and reindexing the dabtree, though this would have to be performed with the parent directory still locked. 3. Same as above, but remove the old parent pointer entry and add a new one atomically. 4. Change the ondisk xattr format to `(parent_inum, name) → (parent_gen)`, which would provide the attr name uniqueness that we require, without forcing repair code to update the dirent position. Unfortunately, this requires changes to the xattr code to support attr names as long as 263 bytes. 5. Change the ondisk xattr format to `(parent_inum, hash(name)) → (name, parent_gen)`. If the hash is sufficiently resistant to collisions (e.g. sha256) then this should provide the attr name uniqueness that we require. Names shorter than 247 bytes could be stored directly. 6. Change the ondisk xattr format to `(dirent_name) → (parent_ino, parent_gen)`. This format doesn't require any of the complicated nested name hashing of the previous suggestions. However, it was discovered that multiple hardlinks to the same inode with the same filename caused performance problems with hashed xattr lookups, so the parent inumber is now xor'd into the hash index. In the end, it was decided that solution #6 was the most compact and the most performant. A new hash function was designed for parent pointers. |

### Case Study: Repairing Directories with Parent Pointers

Directory rebuilding uses a [coordinated inode scan](full-filesystem-scans.md#coordinated-inode-scans) and a [directory entry live update hook](full-filesystem-scans.md#live-updates-during-a-scan) as follows:

1.  Set up a temporary directory for generating the new directory structure, an xfblob for storing entry names, and an xfarray for stashing the fixed size fields involved in a directory update: `(child inumber, add vs. remove, name cookie, ftype)`.
2.  Set up an inode scanner and hook into the directory entry code to receive updates on directory operations.
3.  For each parent pointer found in each file scanned, decide if the parent pointer references the directory of interest. If so:
    1.  Stash the parent pointer name and an addname entry for this dirent in the xfblob and xfarray, respectively.
    2.  When finished scanning that file or the kernel memory consumption exceeds a threshold, flush the stashed updates to the temporary directory.
4.  For each live directory update received via the hook, decide if the child has already been scanned. If so:
    1.  Stash the parent pointer name an addname or removename entry for this dirent update in the xfblob and xfarray for later. We cannot write directly to the temporary directory because hook functions are not allowed to modify filesystem metadata. Instead, we stash updates in the xfarray and rely on the scanner thread to apply the stashed updates to the temporary directory.
5.  When the scan is complete, replay any stashed entries in the xfarray.
6.  When the scan is complete, atomically exchange the contents of the temporary directory and the directory being repaired. The temporary directory now contains the damaged directory structure.
7.  Reap the temporary directory.

The proposed patchset is the [parent pointers directory repair](https://git.kernel.org/pub/scm/linux/kernel/git/djwong/xfs-linux.git/log/?h=pptrs-fsck) series.

### Case Study: Repairing Parent Pointers

Online reconstruction of a file's parent pointer information works similarly to directory reconstruction:

1.  Set up a temporary file for generating a new extended attribute structure, an xfblob for storing parent pointer names, and an xfarray for stashing the fixed size fields involved in a parent pointer update: `(parent inumber, parent generation, add vs. remove, name cookie)`.
2.  Set up an inode scanner and hook into the directory entry code to receive updates on directory operations.
3.  For each directory entry found in each directory scanned, decide if the dirent references the file of interest. If so:
    1.  Stash the dirent name and an addpptr entry for this parent pointer in the xfblob and xfarray, respectively.
    2.  When finished scanning the directory or the kernel memory consumption exceeds a threshold, flush the stashed updates to the temporary file.
4.  For each live directory update received via the hook, decide if the parent has already been scanned. If so:
    1.  Stash the dirent name and an addpptr or removepptr entry for this dirent update in the xfblob and xfarray for later. We cannot write parent pointers directly to the temporary file because hook functions are not allowed to modify filesystem metadata. Instead, we stash updates in the xfarray and rely on the scanner thread to apply the stashed parent pointer updates to the temporary file.
5.  When the scan is complete, replay any stashed entries in the xfarray.
6.  Copy all non-parent pointer extended attributes to the temporary file.
7.  When the scan is complete, atomically exchange the mappings of the attribute forks of the temporary file and the file being repaired. The temporary file now contains the damaged extended attribute structure.
8.  Reap the temporary file.

The proposed patchset is the [parent pointers repair](https://git.kernel.org/pub/scm/linux/kernel/git/djwong/xfs-linux.git/log/?h=pptrs-fsck) series.

### Digression: Offline Checking of Parent Pointers

Examining parent pointers in offline repair works differently because corrupt files are erased long before directory tree connectivity checks are performed. Parent pointer checks are therefore a second pass to be added to the existing connectivity checks:

1.  After the set of surviving files has been established (phase 6), walk the surviving directories of each AG in the filesystem. This is already performed as part of the connectivity checks.
2.  For each directory entry found,
    1.  If the name has already been stored in the xfblob, then use that cookie and skip the next step.
    2.  Otherwise, record the name in an xfblob, and remember the xfblob cookie. Unique mappings are critical for
        1.  Deduplicating names to reduce memory usage, and
        2.  Creating a stable sort key for the parent pointer indexes so that the parent pointer validation described below will work.
    3.  Store `(child_ag_inum, parent_inum, parent_gen, name_hash, name_len, name_cookie)` tuples in a per-AG in-memory slab. The `name_hash` referenced in this section is the regular directory entry name hash, not the specialized one used for parent pointer xattrs.
3.  For each AG in the filesystem,
    1.  Sort the per-AG tuple set in order of `child_ag_inum`, `parent_inum`, `name_hash`, and `name_cookie`. Having a single `name_cookie` for each `name` is critical for handling the uncommon case of a directory containing multiple hardlinks to the same file where all the names hash to the same value.
    2.  For each inode in the AG,
        1.  Scan the inode for parent pointers. For each parent pointer found,
            1.  Validate the ondisk parent pointer. If validation fails, move on to the next parent pointer in the file.
            2.  If the name has already been stored in the xfblob, then use that cookie and skip the next step.
            3.  Record the name in a per-file xfblob, and remember the xfblob cookie.
            4.  Store `(parent_inum, parent_gen, name_hash, name_len, name_cookie)` tuples in a per-file slab.
        2.  Sort the per-file tuples in order of `parent_inum`, `name_hash`, and `name_cookie`.
        3.  Position one slab cursor at the start of the inode's records in the per-AG tuple slab. This should be trivial since the per-AG tuples are in child inumber order.
        4.  Position a second slab cursor at the start of the per-file tuple slab.
        5.  Iterate the two cursors in lockstep, comparing the `parent_ino`, `name_hash`, and `name_cookie` fields of the records under each cursor:
            1.  If the per-AG cursor is at a lower point in the keyspace than the per-file cursor, then the per-AG cursor points to a missing parent pointer. Add the parent pointer to the inode and advance the per-AG cursor.
            2.  If the per-file cursor is at a lower point in the keyspace than the per-AG cursor, then the per-file cursor points to a dangling parent pointer. Remove the parent pointer from the inode and advance the per-file cursor.
            3.  Otherwise, both cursors point at the same parent pointer. Update the parent_gen component if necessary. Advance both cursors.
4.  Move on to examining link counts, as we do today.

The proposed patchset is the [offline parent pointers repair](https://git.kernel.org/pub/scm/linux/kernel/git/djwong/xfsprogs-dev.git/log/?h=pptrs-fsck) series.

Rebuilding directories from parent pointers in offline repair would be very challenging because xfs_repair currently uses two single-pass scans of the filesystem during phases 3 and 4 to decide which files are corrupt enough to be zapped. This scan would have to be converted into a multi-pass scan:

1.  The first pass of the scan zaps corrupt inodes, forks, and attributes much as it does now. Corrupt directories are noted but not zapped.
2.  The next pass records parent pointers pointing to the directories noted as being corrupt in the first pass. This second pass may have to happen after the phase 4 scan for duplicate blocks, if phase 4 is also capable of zapping directories.
3.  The third pass resets corrupt directories to an empty shortform directory. Free space metadata has not been ensured yet, so repair cannot yet use the directory building code in libxfs.
4.  At the start of phase 6, space metadata have been rebuilt. Use the parent pointer information recorded during step 2 to reconstruct the dirents and add them to the now-empty directories.

This code has not yet been constructed.

### Case Study: Directory Tree Structure

As mentioned earlier, the filesystem directory tree is supposed to be a directed acylic graph structure. However, each node in this graph is a separate `xfs_inode` object with its own locks, which makes validating the tree qualities difficult. Fortunately, non-directories are allowed to have multiple parents and cannot have children, so only directories need to be scanned. Directories typically constitute 5-10% of the files in a filesystem, which reduces the amount of work dramatically.

If the directory tree could be frozen, it would be easy to discover cycles and disconnected regions by running a depth (or breadth) first search downwards from the root directory and marking a bitmap for each directory found. At any point in the walk, trying to set an already set bit means there is a cycle. After the scan completes, XORing the marked inode bitmap with the inode allocation bitmap reveals disconnected inodes. However, one of online repair's design goals is to avoid locking the entire filesystem unless it's absolutely necessary. Directory tree updates can move subtrees across the scanner wavefront on a live filesystem, so the bitmap algorithm cannot be applied.

Directory parent pointers enable an incremental approach to validation of the tree structure. Instead of using one thread to scan the entire filesystem, multiple threads can walk from individual subdirectories upwards towards the root. For this to work, all directory entries and parent pointers must be internally consistent, each directory entry must have a parent pointer, and the link counts of all directories must be correct. Each scanner thread must be able to take the IOLOCK of an alleged parent directory while holding the IOLOCK of the child directory to prevent either directory from being moved within the tree. This is not possible since the VFS does not take the IOLOCK of a child subdirectory when moving that subdirectory, so instead the scanner stabilizes the parent -> child relationship by taking the ILOCKs and installing a dirent update hook to detect changes.

The scanning process uses a dirent hook to detect changes to the directories mentioned in the scan data. The scan works as follows:

1.  For each subdirectory in the filesystem,
    1.  For each parent pointer of that subdirectory,
        1.  Create a path object for that parent pointer, and mark the subdirectory inode number in the path object's bitmap.
        2.  Record the parent pointer name and inode number in a path structure.
        3.  If the alleged parent is the subdirectory being scrubbed, the path is a cycle. Mark the path for deletion and repeat step 1a with the next subdirectory parent pointer.
        4.  Try to mark the alleged parent inode number in a bitmap in the path object. If the bit is already set, then there is a cycle in the directory tree. Mark the path as a cycle and repeat step 1a with the next subdirectory parent pointer.
        5.  Load the alleged parent. If the alleged parent is not a linked directory, abort the scan because the parent pointer information is inconsistent.
        6.  For each parent pointer of this alleged ancestor directory,
            1.  Record the parent pointer name and inode number in the path object if no parent has been set for that level.
            2.  If an ancestor has more than one parent, mark the path as corrupt. Repeat step 1a with the next subdirectory parent pointer.
            3.  Repeat steps 1a3-1a6 for the ancestor identified in step 1a6a. This repeats until the directory tree root is reached or no parents are found.
        7.  If the walk terminates at the root directory, mark the path as ok.
        8.  If the walk terminates without reaching the root, mark the path as disconnected.
2.  If the directory entry update hook triggers, check all paths already found by the scan. If the entry matches part of a path, mark that path and the scan stale. When the scanner thread sees that the scan has been marked stale, it deletes all scan data and starts over.

Repairing the directory tree works as follows:

1.  Walk each path of the target subdirectory.
    1.  Corrupt paths and cycle paths are counted as suspect.
    2.  Paths already marked for deletion are counted as bad.
    3.  Paths that reached the root are counted as good.
2.  If the subdirectory is either the root directory or has zero link count, delete all incoming directory entries in the immediate parents. Repairs are complete.
3.  If the subdirectory has exactly one path, set the dotdot entry to the parent and exit.
4.  If the subdirectory has at least one good path, delete all the other incoming directory entries in the immediate parents.
5.  If the subdirectory has no good paths and more than one suspect path, delete all the other incoming directory entries in the immediate parents.
6.  If the subdirectory has zero paths, attach it to the lost and found.

The proposed patches are in the [directory tree repair](https://git.kernel.org/pub/scm/linux/kernel/git/djwong/xfs-linux.git/log/?h=scrub-directory-tree) series.
