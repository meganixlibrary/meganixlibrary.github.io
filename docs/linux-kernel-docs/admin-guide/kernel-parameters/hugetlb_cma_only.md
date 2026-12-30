---
title: "The kernel's command-line parameters: hugetlb_cma_only="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=hugetlb_cma_only%3D,-%5BHW%2CCMA%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: hugetlb_cma_only=

```
hugetlb_cma_only=
                [HW,CMA,EARLY] When allocating new HugeTLB pages, only
                try to allocate from the CMA areas.

                This option does nothing if hugetlb_cma= is not also
                specified.
```
