---
title: "The kernel's command-line parameters: hugepagesz="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=hugepagesz%3D,-%5BHW%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: hugepagesz=

```
hugepagesz=
                [HW,EARLY] The size of the HugeTLB pages.  This is
                used in conjunction with hugepages (above) to
                allocate huge pages of a specific size at boot. The
                pair hugepagesz=X hugepages=Y can be specified once
                for each supported huge page size. Huge page sizes
                are architecture dependent. See also
                Documentation/admin-guide/mm/hugetlbpage.rst.
                Format: size[KMG]
```
