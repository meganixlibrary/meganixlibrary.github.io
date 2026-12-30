---
title: "The kernel's command-line parameters: module.async_probe="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=module.async_probe%3D%3Cbool%3E,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: module.async_probe=

```
module.async_probe=<bool>
                [KNL] When set to true, modules will use async probing
                by default. To enable/disable async probing for a
                specific module, use the module specific control that
                is documented under <module>.async_probe. When both
                module.async_probe and <module>.async_probe are
                specified, <module>.async_probe takes precedence for
                the specific module.
```
