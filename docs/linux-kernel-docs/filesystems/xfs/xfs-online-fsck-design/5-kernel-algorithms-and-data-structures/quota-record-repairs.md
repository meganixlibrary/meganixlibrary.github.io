---
title: "XFS Online Fsck Design: 5. Kernel Algorithms and Data Structures: Quota Record Repairs"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/filesystems/xfs/xfs-online-fsck-design.html#quota-record-repairs"
license: "GPL-2.0-only"
part_of: "filesystems/xfs/xfs-online-fsck-design/5-kernel-algorithms-and-data-structures.md"
---

# XFS Online Fsck Design: 5. Kernel Algorithms and Data Structures: Quota Record Repairs

Similar to inodes, quota records ("dquots") also have both ondisk records and an in-memory representation, and hence are subject to the same cache coherency issues. Somewhat confusingly, both are known as dquots in the XFS codebase.

The only repairs that should be made to the ondisk quota record buffers are whatever is necessary to get the in-core structure loaded. Once the in-memory representation is loaded, the only attributes needing checking are obviously bad limits and timer values.

Quota usage counters are checked, repaired, and discussed separately in the section about [live quotacheck](full-filesystem-scans.md#case-study-quota-counter-checking).

The proposed patchset is the [quota](https://git.kernel.org/pub/scm/linux/kernel/git/djwong/xfs-linux.git/log/?h=repair-quota) repair series.
