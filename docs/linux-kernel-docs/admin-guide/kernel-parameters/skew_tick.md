---
title: "The kernel's command-line parameters: skew_tick="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=skew_tick%3D,-%5BKNL%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: skew_tick=

```
skew_tick=      [KNL,EARLY] Offset the periodic timer tick per cpu to mitigate
                xtime_lock contention on larger systems, and/or RCU lock
                contention on all systems with CONFIG_MAXSMP set.
                Format: { "0" | "1" }
                0 -- disable. (may be 1 via CONFIG_CMDLINE="skew_tick=1"
                1 -- enable.
                Note: increases power consumption, thus should only be
                enabled if running jitter sensitive (HPC/RT) workloads.
```
