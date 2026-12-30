---
title: "The kernel's command-line parameters: refscale.lookup_instances="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=refscale.lookup_instances%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: refscale.lookup_instances=

```
refscale.lookup_instances= [KNL]
                Number of data elements to use for the forms of
                SLAB_TYPESAFE_BY_RCU testing.  A negative number
                is negated and multiplied by nr_cpu_ids, while
                zero specifies nr_cpu_ids.
```
