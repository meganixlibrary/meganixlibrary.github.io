---
title: "The kernel's command-line parameters: swiotlb="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=swiotlb%3D,-%5BARM%2CPPC%2CMIPS%2CX86%2CS390%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: swiotlb=

```
swiotlb=        [ARM,PPC,MIPS,X86,S390,EARLY]
                Format: { <int> [,<int>] | force | noforce }
                <int> -- Number of I/O TLB slabs
                <int> -- Second integer after comma. Number of swiotlb
                         areas with their own lock. Will be rounded up
                         to a power of 2.
                force -- force using of bounce buffers even if they
                         wouldn't be automatically used by the kernel
                noforce -- Never use bounce buffers (for debugging)
```
