---
title: "The kernel's command-line parameters: page_alloc.shuffle="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=page_alloc.shuffle%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: page_alloc.shuffle=

```
page_alloc.shuffle=
                [KNL] Boolean flag to control whether the page allocator
                should randomize its free lists. This parameter can be
                used to enable/disable page randomization. The state of
                the flag can be read from sysfs at:
                /sys/module/page_alloc/parameters/shuffle.
                This parameter is only available if CONFIG_SHUFFLE_PAGE_ALLOCATOR=y.
```
