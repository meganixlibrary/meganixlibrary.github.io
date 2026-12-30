---
title: "The kernel's command-line parameters: early_page_ext"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=early_page_ext,-%5BKNL%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: early_page_ext

```
early_page_ext [KNL,EARLY] Enforces page_ext initialization to earlier
                stages so cover more early boot allocations.
                Please note that as side effect some optimizations
                might be disabled to achieve that (e.g. parallelized
                memory initialization is disabled) so the boot process
                might take longer, especially on systems with a lot of
                memory. Available with CONFIG_PAGE_EXTENSION=y.
```
