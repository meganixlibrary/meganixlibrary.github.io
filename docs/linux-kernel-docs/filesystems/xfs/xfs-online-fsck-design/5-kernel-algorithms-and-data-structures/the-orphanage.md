---
title: "XFS Online Fsck Design: 5. Kernel Algorithms and Data Structures: The Orphanage"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/filesystems/xfs/xfs-online-fsck-design.html#the-orphanage"
license: "GPL-2.0-only"
part_of: "filesystems/xfs/xfs-online-fsck-design/5-kernel-algorithms-and-data-structures.md"
---

# XFS Online Fsck Design: 5. Kernel Algorithms and Data Structures: The Orphanage

Filesystems present files as a directed, and hopefully acyclic, graph. In other words, a tree. The root of the filesystem is a directory, and each entry in a directory points downwards either to more subdirectories or to non-directory files. Unfortunately, a disruption in the directory graph pointers result in a disconnected graph, which makes files impossible to access via regular path resolution.

Without parent pointers, the directory parent pointer online scrub code can detect a dotdot entry pointing to a parent directory that doesn't have a link back to the child directory and the file link count checker can detect a file that isn't pointed to by any directory in the filesystem. If such a file has a positive link count, the file is an orphan.

With parent pointers, directories can be rebuilt by scanning parent pointers and parent pointers can be rebuilt by scanning directories. This should reduce the incidence of files ending up in `/lost+found`.

When orphans are found, they should be reconnected to the directory tree. Offline fsck solves the problem by creating a directory `/lost+found` to serve as an orphanage, and linking orphan files into the orphanage by using the inumber as the name. Reparenting a file to the orphanage does not reset any of its permissions or ACLs.

This process is more involved in the kernel than it is in userspace. The directory and file link count repair setup functions must use the regular VFS mechanisms to create the orphanage directory with all the necessary security attributes and dentry cache entries, just like a regular directory tree modification.

Orphaned files are adopted by the orphanage as follows:

1.  Call `xrep_orphanage_try_create` at the start of the scrub setup function to try to ensure that the lost and found directory actually exists. This also attaches the orphanage directory to the scrub context.
2.  If the decision is made to reconnect a file, take the IOLOCK of both the orphanage and the file being reattached. The `xrep_orphanage_iolock_two` function follows the inode locking strategy discussed earlier.
3.  Use `xrep_adoption_trans_alloc` to reserve resources to the repair transaction.
4.  Call `xrep_orphanage_compute_name` to compute the new name in the orphanage.
5.  If the adoption is going to happen, call `xrep_adoption_reparent` to reparent the orphaned file into the lost and found and invalidate the dentry cache.
6.  Call `xrep_adoption_finish` to commit any filesystem updates, release the orphanage ILOCK, and clean the scrub transaction. Call `xrep_adoption_commit` to commit the updates and the scrub transaction.
7.  If a runtime error happens, call `xrep_adoption_cancel` to release all resources.

The proposed patches are in the [orphanage adoption](https://git.kernel.org/pub/scm/linux/kernel/git/djwong/xfs-linux.git/log/?h=repair-orphanage) series.
