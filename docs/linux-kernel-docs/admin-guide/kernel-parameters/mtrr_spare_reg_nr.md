---
title: "The kernel's command-line parameters: mtrr_spare_reg_nr="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=mtrr_spare_reg_nr%3Dn,-%5BX86%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: mtrr_spare_reg_nr=

```
mtrr_spare_reg_nr=n [X86,EARLY]
                Format: <integer>
                Range: 0,7 : spare reg number
                Default : 1
                Used for mtrr cleanup. It is spare mtrr entries number.
                Set to 2 or more if your graphical card needs more.
```
