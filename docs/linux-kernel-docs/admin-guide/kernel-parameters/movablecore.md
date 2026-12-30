---
title: "The kernel's command-line parameters: movablecore="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=movablecore%3D,-%5BKNL%2CX86%2CPPC%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: movablecore=

```
movablecore=    [KNL,X86,PPC,EARLY]
                Format: nn[KMGTPE] | nn%
                This parameter is the complement to kernelcore=, it
                specifies the amount of memory used for migratable
                allocations.  If both kernelcore and movablecore is
                specified, then kernelcore will be at *least* the
                specified value but may be more.  If movablecore on its
                own is specified, the administrator must be careful
                that the amount of memory usable for all allocations
                is not too small.
```
