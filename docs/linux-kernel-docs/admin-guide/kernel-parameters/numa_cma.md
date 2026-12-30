---
title: "The kernel's command-line parameters: numa_cma="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=numa_cma%3D%3Cnode%3E%3Ann%5BMG%5D%5B%2C%3Cnode%3E%3Ann%5BMG%5D%5D,-%5BKNL%2CCMA%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: numa_cma=

```
numa_cma=<node>:nn[MG][,<node>:nn[MG]]
                [KNL,CMA,EARLY]
                Sets the size of kernel numa memory area for
                contiguous memory allocations. It will reserve CMA
                area for the specified node.

                With numa CMA enabled, DMA users on node nid will
                first try to allocate buffer from the numa area
                which is located in node nid, if the allocation fails,
                they will fallback to the global default memory area.
```
