---
title: "The kernel's command-line parameters: slab_nomerge"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=slab_nomerge,-%5BMM%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: slab_nomerge

```
slab_nomerge    [MM]
                Disable merging of slabs with similar size. May be
                necessary if there is some reason to distinguish
                allocs to different slabs, especially in hardened
                environments where the risk of heap overflows and
                layout control by attackers can usually be
                frustrated by disabling merging. This will reduce
                most of the exposure of a heap attack to a single
                cache (risks via metadata attacks are mostly
                unchanged). Debug options disable merging on their
                own.
                For more information see
                Documentation/admin-guide/mm/slab.rst.
                (slub_nomerge legacy name also accepted for now)
```
