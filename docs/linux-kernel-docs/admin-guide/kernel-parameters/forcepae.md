---
title: "The kernel's command-line parameters: forcepae"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=forcepae,-%5BX86%2D32%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: forcepae

```
forcepae        [X86-32]
                Forcefully enable Physical Address Extension (PAE).
                Many Pentium M systems disable PAE but may have a
                functionally usable PAE implementation.
                Warning: use of this parameter will taint the kernel
                and may cause unknown problems.
```
