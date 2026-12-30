---
title: "Control Group v2: Information on Kernel Programming"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/cgroup-v2.html#information-on-kernel-programming"
license: "GPL-2.0-only"
part_of: "admin-guide/cgroup-v2.md"
---

# Control Group v2: Information on Kernel Programming

This section contains kernel programming information in the areas where interacting with cgroup is necessary. cgroup core and controllers are not covered.

## Filesystem Support for Writeback

A filesystem can support cgroup writeback by updating address_space_operations->writepages() to annotate bio's using the following two functions.

> - **wbc_init_bio(@wbc, @bio)**
>
>   Should be called for each bio carrying writeback data and associates the bio with the inode's owner cgroup and the corresponding request queue. This must be called after a queue (device) has been associated with the bio and before submission.
>
> - **wbc_account_cgroup_owner(@wbc, @folio, @bytes)**
>
>   Should be called for each data segment being written out. While this function doesn't care exactly when it's called during the writeback session, it's the easiest and most natural to call it as data segments are added to a bio.

With writeback bio's annotated, cgroup support can be enabled per super_block by setting SB_I_CGROUPWB in ->s_iflags. This allows for selective disabling of cgroup writeback support which is helpful when certain filesystem features, e.g. journaled data mode, are incompatible.

wbc_init_bio() binds the specified bio to its cgroup. Depending on the configuration, the bio may be executed at a lower priority and if the writeback session is holding shared resources, e.g. a journal entry, may lead to priority inversion. There is no one easy solution for the problem. Filesystems can try to work around specific problem cases by skipping wbc_init_bio() and using bio_associate_blkg() directly.
