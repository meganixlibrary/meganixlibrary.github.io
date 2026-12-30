---
title: "The kernel's command-line parameters: slab_max_order="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=slab_max_order%3D,-%5BMM%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: slab_max_order=

```
slab_max_order= [MM]
                Determines the maximum allowed order for slabs.
                A high setting may cause OOMs due to memory
                fragmentation. For more information see
                Documentation/admin-guide/mm/slab.rst.
                (slub_max_order legacy name also accepted for now)
```
