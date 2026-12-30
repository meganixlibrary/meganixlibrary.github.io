---
title: "The kernel's command-line parameters: smp.panic_on_ipistall="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=smp.panic_on_ipistall%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: smp.panic_on_ipistall=

```
smp.panic_on_ipistall= [KNL]
                If a csd_lock_timeout extends for more than
                the specified number of milliseconds, panic the
                system.  By default, let CSD-lock acquisition
                take as long as they take.  Specifying 300,000
                for this value provides a 5-minute timeout.
```
