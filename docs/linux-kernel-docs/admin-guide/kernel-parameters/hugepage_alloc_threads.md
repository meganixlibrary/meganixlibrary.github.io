---
title: "The kernel's command-line parameters: hugepage_alloc_threads="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=hugepage_alloc_threads%3D,-%5BHW%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: hugepage_alloc_threads=

```
hugepage_alloc_threads=
                [HW] The number of threads that should be used to
                allocate hugepages during boot. This option can be
                used to improve system bootup time when allocating
                a large amount of huge pages.
                The default value is 25% of the available hardware threads.

                Note that this parameter only applies to non-gigantic huge pages.
```
