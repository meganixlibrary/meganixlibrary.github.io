---
title: "The kernel's command-line parameters: boot_delay="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=boot_delay%3D,-%5BKNL%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: boot_delay=

```
boot_delay=     [KNL,EARLY]
                Milliseconds to delay each printk during boot.
                Only works if CONFIG_BOOT_PRINTK_DELAY is enabled,
                and you may also have to specify "lpj=".  Boot_delay
                values larger than 10 seconds (10000) are assumed
                erroneous and ignored.
                Format: integer
```
