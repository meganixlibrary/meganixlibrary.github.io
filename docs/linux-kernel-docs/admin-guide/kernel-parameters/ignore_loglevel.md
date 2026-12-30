---
title: "The kernel's command-line parameters: ignore_loglevel"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=ignore_loglevel,-%5BKNL%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: ignore_loglevel

```
ignore_loglevel [KNL,EARLY]
                Ignore loglevel setting - this will print /all/
                kernel messages to the console. Useful for debugging.
                We also add it as printk module parameter, so users
                could change it dynamically, usually by
                /sys/module/printk/parameters/ignore_loglevel.
```
