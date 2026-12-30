---
title: "The kernel's command-line parameters: smp.csd_lock_timeout="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=smp.csd_lock_timeout%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: smp.csd_lock_timeout=

```
smp.csd_lock_timeout= [KNL]
                Specify the period of time in milliseconds
                that smp_call_function() and friends will wait
                for a CPU to release the CSD lock.  This is
                useful when diagnosing bugs involving CPUs
                disabling interrupts for extended periods
                of time.  Defaults to 5,000 milliseconds, and
                setting a value of zero disables this feature.
                This feature may be more efficiently disabled
                using the csdlock_debug- kernel parameter.
```
