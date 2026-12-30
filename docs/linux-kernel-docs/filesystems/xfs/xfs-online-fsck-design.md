---
title: "XFS Online Fsck Design"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/filesystems/xfs/xfs-online-fsck-design.html"
license: "GPL-2.0-only"
---

# XFS Online Fsck Design

This document captures the design of the online filesystem check feature for XFS. The purpose of this document is threefold:

- To help kernel distributors understand exactly what the XFS online fsck feature is, and issues about which they should be aware.
- To help people reading the code to familiarize themselves with the relevant concepts and design points before they start digging into the code.
- To help developers maintaining the system by capturing the reasons supporting higher level decision making.

As the online fsck code is merged, the links in this document to topic branches will be replaced with links to code.

This document is licensed under the terms of the GNU Public License, v2. The primary author is Darrick J. Wong.

This design document is split into seven parts. Part 1 defines what fsck tools are and the motivations for writing a new one. Parts 2 and 3 present a high level overview of how online fsck process works and how it is tested to ensure correct functionality. Part 4 discusses the user interface and the intended usage modes of the new program. Parts 5 and 6 show off the high level components and how they fit together, and then present case studies of how each repair function actually works. Part 7 sums up what has been discussed so far and speculates about what else might be built atop online fsck.

## Parts of this page

- [1. What is a Filesystem Check?](xfs-online-fsck-design/1-what-is-a-filesystem-check.md)
- [2. Theory of Operation](xfs-online-fsck-design/2-theory-of-operation.md)
- [3. Testing Plan](xfs-online-fsck-design/3-testing-plan.md)
- [4. User Interface](xfs-online-fsck-design/4-user-interface.md)
- [5. Kernel Algorithms and Data Structures](xfs-online-fsck-design/5-kernel-algorithms-and-data-structures.md)
- [6. Userspace Algorithms and Data Structures](xfs-online-fsck-design/6-userspace-algorithms-and-data-structures.md)
- [7. Conclusion and Future Work](xfs-online-fsck-design/7-conclusion-and-future-work.md)
