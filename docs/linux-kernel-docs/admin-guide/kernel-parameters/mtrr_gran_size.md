---
title: "The kernel's command-line parameters: mtrr_gran_size="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=mtrr_gran_size%3Dnn%5BKMG%2CX86%2CEARLY%5D,-Used"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: mtrr_gran_size=

```
mtrr_gran_size=nn[KMG,X86,EARLY]
                Used for mtrr cleanup. It is granularity of mtrr block.
                Default is 1.
                Large value could prevent small alignment from
                using up MTRRs.
```
