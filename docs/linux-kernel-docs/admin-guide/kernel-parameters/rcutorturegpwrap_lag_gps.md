---
title: "The kernel's command-line parameters: rcutorture.gpwrap_lag_gps="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcutorture.gpwrap_lag_gps%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcutorture.gpwrap_lag_gps=

```
rcutorture.gpwrap_lag_gps= [KNL]
                Set the value for grace-period wrap lag during
                active lag testing periods. This controls how many
                grace periods differences we tolerate between
                rdp and rnp's gp_seq before setting overflow flag.
                The default is always set to 8.
```
