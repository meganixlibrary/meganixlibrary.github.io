---
title: "The kernel's command-line parameters: rcutorture.preempt_duration="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcutorture.preempt_duration%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcutorture.preempt_duration=

```
rcutorture.preempt_duration= [KNL]
                Set duration (in milliseconds) of preemptions
                by a high-priority FIFO real-time task.  Set to
                zero (the default) to disable.  The CPUs to
                preempt are selected randomly from the set that
                are online at a given point in time.  Races with
                CPUs going offline are ignored, with that attempt
                at preemption skipped.
```
