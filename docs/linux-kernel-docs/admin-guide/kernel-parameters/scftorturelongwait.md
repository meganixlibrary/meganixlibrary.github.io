---
title: "The kernel's command-line parameters: scftorture.longwait="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=scftorture.longwait%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: scftorture.longwait=

```
scftorture.longwait= [KNL]
                Request ridiculously long waits randomly selected
                up to the chosen limit in seconds.  Zero (the
                default) disables this feature.  Please note
                that requesting even small non-zero numbers of
                seconds can result in RCU CPU stall warnings,
                softlockup complaints, and so on.
```
