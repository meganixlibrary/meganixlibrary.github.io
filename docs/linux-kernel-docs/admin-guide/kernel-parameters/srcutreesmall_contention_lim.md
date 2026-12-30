---
title: "The kernel's command-line parameters: srcutree.small_contention_lim"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=srcutree.small_contention_lim,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: srcutree.small_contention_lim

```
srcutree.small_contention_lim [KNL]
                Specifies the number of update-side contention
                events per jiffy will be tolerated before
                initiating a conversion of an srcu_struct
                structure to big form.  Note that the value of
                srcutree.convert_to_big must have the 0x10 bit
                set for contention-based conversions to occur.
```
