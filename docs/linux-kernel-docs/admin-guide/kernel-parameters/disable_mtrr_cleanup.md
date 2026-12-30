---
title: "The kernel's command-line parameters: disable_mtrr_cleanup"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=disable_mtrr_cleanup,-%5BX86%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: disable_mtrr_cleanup

```
disable_mtrr_cleanup [X86,EARLY]
                The kernel tries to adjust MTRR layout from continuous
                to discrete, to make X server driver able to add WB
                entry later. This parameter disables that.
```
