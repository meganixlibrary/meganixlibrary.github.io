---
title: "The kernel's command-line parameters: i8042.reset"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=i8042.reset,-%5BHW%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: i8042.reset

```
i8042.reset     [HW] Reset the controller during init, cleanup and
                     suspend-to-ram transitions, only during s2r
                     transitions, or never reset
                Format: { 1 | Y | y | 0 | N | n }
                1, Y, y: always reset controller
                0, N, n: don't ever reset controller
                Default: only on s2r transitions on x86; most other
                architectures force reset to be always executed
```
