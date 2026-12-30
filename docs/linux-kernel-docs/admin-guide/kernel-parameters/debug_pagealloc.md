---
title: "The kernel's command-line parameters: debug_pagealloc="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=debug_pagealloc%3D,-%5BKNL%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: debug_pagealloc=

```
debug_pagealloc=
                [KNL,EARLY] When CONFIG_DEBUG_PAGEALLOC is set, this parameter
                enables the feature at boot time. By default, it is
                disabled and the system will work mostly the same as a
                kernel built without CONFIG_DEBUG_PAGEALLOC.
                Note: to get most of debug_pagealloc error reports, it's
                useful to also enable the page_owner functionality.
                on: enable the feature
```
