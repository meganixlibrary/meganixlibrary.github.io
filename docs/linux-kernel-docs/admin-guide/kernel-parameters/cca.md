---
title: "The kernel's command-line parameters: cca="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=cca%3D,-%5BMIPS%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: cca=

```
cca=            [MIPS,EARLY] Override the kernel pages' cache coherency
                algorithm.  Accepted values range from 0 to 7
                inclusive. See arch/mips/include/asm/pgtable-bits.h
                for platform specific values (SB1, Loongson3 and
                others).
```
