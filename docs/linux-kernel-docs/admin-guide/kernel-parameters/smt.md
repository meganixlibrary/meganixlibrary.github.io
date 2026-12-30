---
title: "The kernel's command-line parameters: smt="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=smt%3D,-%5BKNL%2CMIPS%2CS390%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: smt=

```
smt=            [KNL,MIPS,S390,EARLY] Set the maximum number of threads
                (logical CPUs) to use per physical CPU on systems
                capable of symmetric multithreading (SMT). Will
                be capped to the actual hardware limit.
                Format: <integer>
                Default: -1 (no limit)
```
