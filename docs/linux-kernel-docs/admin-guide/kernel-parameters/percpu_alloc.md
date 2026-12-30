---
title: "The kernel's command-line parameters: percpu_alloc="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=percpu_alloc%3D,-%5BMM%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: percpu_alloc=

```
percpu_alloc=   [MM,EARLY]
                Select which percpu first chunk allocator to use.
                Currently supported values are "embed" and "page".
                Archs may support subset or none of the selections.
                See comments in mm/percpu.c for details on each
                allocator.  This parameter is primarily for debugging
                and performance comparison.
```
