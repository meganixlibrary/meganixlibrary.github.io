---
title: "The kernel's command-line parameters: ima.ahash_minsize="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=ima.ahash_minsize%3D,-%5BIMA%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: ima.ahash_minsize=

```
ima.ahash_minsize= [IMA] Minimum file size for asynchronous hash usage
                Format: <min_file_size>
                Set the minimal file size for using asynchronous hash.
                If left unspecified, ahash usage is disabled.

                ahash performance varies for different data sizes on
                different crypto accelerators. This option can be used
                to achieve the best performance for a particular HW.
```
