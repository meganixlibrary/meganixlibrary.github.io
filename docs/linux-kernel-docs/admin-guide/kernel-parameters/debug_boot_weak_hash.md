---
title: "The kernel's command-line parameters: debug_boot_weak_hash"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=debug_boot_weak_hash,-%5BKNL%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: debug_boot_weak_hash

```
debug_boot_weak_hash
                [KNL,EARLY] Enable printing [hashed] pointers early in the
                boot sequence.  If enabled, we use a weak hash instead
                of siphash to hash pointers.  Use this option if you are
                seeing instances of '(___ptrval___)') and need to see a
                value (hashed pointer) instead. Cryptographically
                insecure, please do not use on production kernels.
```
