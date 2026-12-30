---
title: "The kernel's command-line parameters: cma="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=cma%3Dnn%5BMG%5D%40%5Bstart%5BMG%5D%5B%2Dend%5BMG%5D%5D%5D,-%5BKNL%2CCMA%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: cma=

```
cma=nn[MG]@[start[MG][-end[MG]]]
                [KNL,CMA,EARLY]
                Sets the size of kernel global memory area for
                contiguous memory allocations and optionally the
                placement constraint by the physical address range of
                memory allocations. A value of 0 disables CMA
                altogether. For more information, see
                kernel/dma/contiguous.c
```
