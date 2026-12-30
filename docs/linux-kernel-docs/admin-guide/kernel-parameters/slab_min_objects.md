---
title: "The kernel's command-line parameters: slab_min_objects="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=slab_min_objects%3D,-%5BMM%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: slab_min_objects=

```
slab_min_objects=       [MM]
                The minimum number of objects per slab. SLUB will
                increase the slab order up to slab_max_order to
                generate a sufficiently large slab able to contain
                the number of objects indicated. The higher the number
                of objects the smaller the overhead of tracking slabs
                and the less frequently locks need to be acquired.
                For more information see
                Documentation/admin-guide/mm/slab.rst.
                (slub_min_objects legacy name also accepted for now)
```
