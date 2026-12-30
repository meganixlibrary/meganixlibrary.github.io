---
title: "The kernel's command-line parameters: writecombine="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=writecombine%3D,-%5BLOONGARCH%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: writecombine=

```
writecombine=   [LOONGARCH,EARLY] Control the MAT (Memory Access
                Type) of ioremap_wc().

                on   - Enable writecombine, use WUC for ioremap_wc()
                off  - Disable writecombine, use SUC for ioremap_wc()
```
