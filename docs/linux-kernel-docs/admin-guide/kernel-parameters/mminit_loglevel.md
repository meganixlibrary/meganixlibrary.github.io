---
title: "The kernel's command-line parameters: mminit_loglevel="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=mminit_loglevel%3D,-%5BKNL%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: mminit_loglevel=

```
mminit_loglevel=
                [KNL,EARLY] When CONFIG_DEBUG_MEMORY_INIT is set, this
                parameter allows control of the logging verbosity for
                the additional memory initialisation checks. A value
                of 0 disables mminit logging and a level of 4 will
                log everything. Information is printed at KERN_DEBUG
                so loglevel=8 may also need to be specified.
```
