---
title: "The kernel's command-line parameters: ima.ahash_bufsize="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=ima.ahash_bufsize%3D,-%5BIMA%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: ima.ahash_bufsize=

```
ima.ahash_bufsize= [IMA] Asynchronous hash buffer size
                Format: <bufsize>
                Set hashing buffer size. Default: 4k.

                ahash performance varies for different chunk sizes on
                different crypto accelerators. This option can be used
                to achieve best performance for particular HW.
```
