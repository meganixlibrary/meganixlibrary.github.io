---
title: "The kernel's command-line parameters: dma_debug_entries="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=dma_debug_entries%3D%3Cnumber%3E,-This"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: dma_debug_entries=

```
dma_debug_entries=<number>
                This option allows to tune the number of preallocated
                entries for DMA-API debugging code. One entry is
                required per DMA-API allocation. Use this if the
                DMA-API debugging code disables itself because the
                architectural default is too low.
```
