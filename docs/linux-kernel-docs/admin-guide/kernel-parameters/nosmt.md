---
title: "The kernel's command-line parameters: nosmt"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=nosmt,-%5BKNL%2CMIPS%2CPPC%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: nosmt

```
nosmt           [KNL,MIPS,PPC,EARLY] Disable symmetric multithreading (SMT).
                Equivalent to smt=1.

                [KNL,X86,PPC,S390] Disable symmetric multithreading (SMT).
                nosmt=force: Force disable SMT, cannot be undone
                             via the sysfs control file.
```
