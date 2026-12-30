---
title: "The kernel's command-line parameters: hugetlb_cma="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=hugetlb_cma%3D,-%5BHW%2CCMA%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: hugetlb_cma=

```
hugetlb_cma=    [HW,CMA,EARLY] The size of a CMA area used for allocation
                of gigantic hugepages. Or using node format, the size
                of a CMA area per node can be specified.
                Format: nn[KMGTPE] or (node format)
                        <node>:nn[KMGTPE][,<node>:nn[KMGTPE]]

                Reserve a CMA area of given size and allocate gigantic
                hugepages using the CMA allocator. If enabled, the
                boot-time allocation of gigantic hugepages is skipped.
```
