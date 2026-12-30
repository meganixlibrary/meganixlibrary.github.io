---
title: "The kernel's command-line parameters: default_hugepagesz="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=default_hugepagesz%3D,-%5BHW%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: default_hugepagesz=

```
default_hugepagesz=
                [HW] The size of the default HugeTLB page. This is
                the size represented by the legacy /proc/ hugepages
                APIs.  In addition, this is the default hugetlb size
                used for shmget(), mmap() and mounting hugetlbfs
                filesystems.  If not specified, defaults to the
                architecture's default huge page size.  Huge page
                sizes are architecture dependent.  See also
                Documentation/admin-guide/mm/hugetlbpage.rst.
                Format: size[KMG]
```
