---
title: "The kernel's command-line parameters: slab_strict_numa"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=slab_strict_numa,-%5BMM%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: slab_strict_numa

```
slab_strict_numa        [MM]
                Support memory policies on a per object level
                in the slab allocator. The default is for memory
                policies to be applied at the folio level when
                a new folio is needed or a partial folio is
                retrieved from the lists. Increases overhead
                in the slab fastpaths but gains more accurate
                NUMA kernel object placement which helps with slow
                interconnects in NUMA systems.
```
