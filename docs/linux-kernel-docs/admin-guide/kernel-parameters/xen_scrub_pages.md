---
title: "The kernel's command-line parameters: xen_scrub_pages="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=xen_scrub_pages%3D,-%5BXEN%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: xen_scrub_pages=

```
xen_scrub_pages=        [XEN]
                Boolean option to control scrubbing pages before giving them back
                to Xen, for use by other domains. Can be also changed at runtime
                with /sys/devices/system/xen_memory/xen_memory0/scrub_pages.
                Default value controlled with CONFIG_XEN_SCRUB_PAGES_DEFAULT.
```
