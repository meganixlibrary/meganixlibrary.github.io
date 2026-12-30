---
title: "The kernel's command-line parameters: align_va_addr="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=align_va_addr%3D,-%5BX86%2D64%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: align_va_addr=

```
align_va_addr=  [X86-64]
                Align virtual addresses by clearing slice [14:12] when
                allocating a VMA at process creation time. This option
                gives you up to 3% performance improvement on AMD F15h
                machines (where it is enabled by default) for a
                CPU-intensive style benchmark, and it can vary highly in
                a microbenchmark depending on workload and compiler.

                32: only for 32-bit processes
                64: only for 64-bit processes
                on: enable for both 32- and 64-bit processes
                off: disable for both 32- and 64-bit processes
```
