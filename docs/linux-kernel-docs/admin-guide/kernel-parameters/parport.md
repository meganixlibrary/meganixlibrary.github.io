---
title: "The kernel's command-line parameters: parport="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=parport%3D,-%5BHW%2CPPT%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: parport=

```
parport=        [HW,PPT] Specify parallel ports. 0 disables.
                Format: { 0 | auto | 0xBBB[,IRQ[,DMA]] }
                Use 'auto' to force the driver to use any
                IRQ/DMA settings detected (the default is to
                ignore detected IRQ/DMA settings because of
                possible conflicts). You can specify the base
                address, IRQ, and DMA settings; IRQ and DMA
                should be numbers, or 'auto' (for using detected
                settings on that particular port), or 'nofifo'
                (to avoid using a FIFO even if it is detected).
                Parallel ports are assigned in the order they
                are specified on the command line, starting
                with parport0.
```
