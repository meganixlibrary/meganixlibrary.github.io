---
title: "The kernel's command-line parameters: locktorture.rt_boost="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=locktorture.rt_boost%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: locktorture.rt_boost=

```
locktorture.rt_boost= [KNL]
                Do periodic testing of real-time lock priority
                boosting.  Select 0 to disable, 1 to boost
                only rt_mutex, and 2 to boost unconditionally.
                Defaults to 2, which might seem to be an
                odd choice, but which should be harmless for
                non-real-time spinlocks, due to their disabling
                of preemption.  Note that non-realtime mutexes
                disable boosting.
```
