---
title: "The kernel's command-line parameters: pnp.debug="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=pnp.debug%3D1,-%5BPNP%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: pnp.debug=

```
pnp.debug=1     [PNP]
                Enable PNP debug messages (depends on the
                CONFIG_PNP_DEBUG_MESSAGES option).  Change at run-time
                via /sys/module/pnp/parameters/debug.  We always show
                current resource usage; turning this on also shows
                possible settings and some assignment information.
```
