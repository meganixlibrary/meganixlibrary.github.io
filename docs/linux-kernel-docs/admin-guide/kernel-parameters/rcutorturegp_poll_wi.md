---
title: "The kernel's command-line parameters: rcutorture.gp_poll_wi="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcutorture.gp_poll_wi%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcutorture.gp_poll_wi=

```
rcutorture.gp_poll_wi= [KNL]
                Nominal wait interval for normal conditional
                grace periods (specified by rcutorture's
                gp_poll and gp_poll_full module parameters),
                in microseconds.  The actual wait interval will
                be randomly selected to nanosecond granularity up
                to this wait interval.  Defaults to 16 jiffies,
                for example, 16,000 microseconds on a system
                with HZ=1000.
```
