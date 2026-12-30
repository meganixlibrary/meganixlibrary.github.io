---
title: "The kernel's command-line parameters: module.sig_enforce"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=module.sig_enforce,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: module.sig_enforce

```
module.sig_enforce
                [KNL] When CONFIG_MODULE_SIG is set, this means that
                modules without (valid) signatures will fail to load.
                Note that if CONFIG_MODULE_SIG_FORCE is set, that
                is always true, so this option does nothing.
```
