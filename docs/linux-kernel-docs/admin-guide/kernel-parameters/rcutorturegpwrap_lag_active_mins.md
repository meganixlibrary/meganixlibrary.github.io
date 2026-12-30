---
title: "The kernel's command-line parameters: rcutorture.gpwrap_lag_active_mins="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcutorture.gpwrap_lag_active_mins%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcutorture.gpwrap_lag_active_mins=

```
rcutorture.gpwrap_lag_active_mins= [KNL]
                Set the duration for which gpwrap lag is active
                within each cycle, in minutes. During this time,
                the grace-period wrap lag will be set to the
                value specified by gpwrap_lag_gps. Default is
                5 minutes.
```
