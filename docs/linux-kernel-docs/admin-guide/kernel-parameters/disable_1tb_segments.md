---
title: "The kernel's command-line parameters: disable_1tb_segments"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=disable_1tb_segments,-%5BPPC%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: disable_1tb_segments

```
disable_1tb_segments [PPC,EARLY]
                Disables the use of 1TB hash page table segments. This
                causes the kernel to fall back to 256MB segments which
                can be useful when debugging issues that require an SLB
                miss to occur.
```
