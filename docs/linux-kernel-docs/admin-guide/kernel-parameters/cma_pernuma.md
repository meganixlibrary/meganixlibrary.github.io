---
title: "The kernel's command-line parameters: cma_pernuma="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=cma_pernuma%3Dnn%5BMG%5D,-%5BKNL%2CCMA%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: cma_pernuma=

```
cma_pernuma=nn[MG]
                [KNL,CMA,EARLY]
                Sets the size of kernel per-numa memory area for
                contiguous memory allocations. A value of 0 disables
                per-numa CMA altogether. And If this option is not
                specified, the default value is 0.
                With per-numa CMA enabled, DMA users on node nid will
                first try to allocate buffer from the pernuma area
                which is located in node nid, if the allocation fails,
                they will fallback to the global default memory area.
```
