---
title: "The /proc Filesystem: Chapter 1: Collecting System Information: In This Chapter"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/filesystems/proc.html#in-this-chapter"
license: "GPL-2.0-only"
part_of: "filesystems/proc/chapter-1-collecting-system-information.md"
---

# The /proc Filesystem: Chapter 1: Collecting System Information: In This Chapter

- Investigating the properties of the pseudo file system /proc and its ability to provide information on the running Linux system
- Examining /proc's structure
- Uncovering various information about the kernel and the processes running on the system

------------------------------------------------------------------------

The proc file system acts as an interface to internal data structures in the kernel. It can be used to obtain information about the system and to change certain kernel parameters at runtime (sysctl).

First, we'll take a look at the read-only parts of /proc. In Chapter 2, we show you how you can use /proc/sys to change settings.
