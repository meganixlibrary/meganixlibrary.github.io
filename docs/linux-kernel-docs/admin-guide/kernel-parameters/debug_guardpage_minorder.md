---
title: "The kernel's command-line parameters: debug_guardpage_minorder="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=debug_guardpage_minorder%3D,-%5BKNL%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: debug_guardpage_minorder=

```
debug_guardpage_minorder=
                [KNL,EARLY] When CONFIG_DEBUG_PAGEALLOC is set, this
                parameter allows control of the order of pages that will
                be intentionally kept free (and hence protected) by the
                buddy allocator. Bigger value increase the probability
                of catching random memory corruption, but reduce the
                amount of memory for normal system use. The maximum
                possible value is MAX_PAGE_ORDER/2.  Setting this
                parameter to 1 or 2 should be enough to identify most
                random memory corruption problems caused by bugs in
                kernel or driver code when a CPU writes to (or reads
                from) a random memory location. Note that there exists
                a class of memory corruptions problems caused by buggy
                H/W or F/W or by drivers badly programming DMA
                (basically when memory is written at bus level and the
                CPU MMU is bypassed) which are not detectable by
                CONFIG_DEBUG_PAGEALLOC, hence this option will not
                help tracking down these problems.
```
