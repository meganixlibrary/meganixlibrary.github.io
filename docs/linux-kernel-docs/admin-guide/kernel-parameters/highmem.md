---
title: "The kernel's command-line parameters: highmem="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=highmem%3Dnn%5BKMG%5D,-%5BKNL%2CBOOT%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: highmem=

```
highmem=nn[KMG] [KNL,BOOT,EARLY] forces the highmem zone to have an exact
                size of <nn>. This works even on boxes that have no
                highmem otherwise. This also works to reduce highmem
                size on bigger boxes.
```
