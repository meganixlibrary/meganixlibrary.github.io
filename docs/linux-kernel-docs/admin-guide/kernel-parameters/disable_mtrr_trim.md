---
title: "The kernel's command-line parameters: disable_mtrr_trim"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=disable_mtrr_trim,-%5BX86%2C"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: disable_mtrr_trim

```
disable_mtrr_trim [X86, Intel and AMD only,EARLY]
                By default the kernel will trim any uncacheable
                memory out of your available memory pool based on
                MTRR settings.  This parameter disables that behavior,
                possibly causing your machine to run very slowly.
```
