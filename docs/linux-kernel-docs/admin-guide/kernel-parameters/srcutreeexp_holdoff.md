---
title: "The kernel's command-line parameters: srcutree.exp_holdoff"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=srcutree.exp_holdoff,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: srcutree.exp_holdoff

```
srcutree.exp_holdoff [KNL]
                Specifies how many nanoseconds must elapse
                since the end of the last SRCU grace period for
                a given srcu_struct until the next normal SRCU
                grace period will be considered for automatic
                expediting.  Set to zero to disable automatic
                expediting.
```
