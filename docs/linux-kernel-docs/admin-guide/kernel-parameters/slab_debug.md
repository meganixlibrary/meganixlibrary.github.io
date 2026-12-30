---
title: "The kernel's command-line parameters: slab_debug="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=slab_debug%5B%3Doptions%5B%2Cslabs%5D%5B%3B%5Boptions%5B%2Cslabs%5D%5D...%5D,-%5BMM%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: slab_debug=

```
slab_debug[=options[,slabs][;[options[,slabs]]...]      [MM]
                Enabling slab_debug allows one to determine the
                culprit if slab objects become corrupted. Enabling
                slab_debug can create guard zones around objects and
                may poison objects when not in use. Also tracks the
                last alloc / free. For more information see
                Documentation/admin-guide/mm/slab.rst.
                (slub_debug legacy name also accepted for now)

                Using this option implies the "no_hash_pointers"
                option which can be undone by adding the
                "hash_pointers=always" option.
```
