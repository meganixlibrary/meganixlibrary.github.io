---
title: "The kernel's command-line parameters: rcutorture.preempt_interval="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcutorture.preempt_interval%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcutorture.preempt_interval=

```
rcutorture.preempt_interval= [KNL]
                Set interval (in milliseconds, defaulting to one
                second) between preemptions by a high-priority
                FIFO real-time task.  This delay is mediated
                by an hrtimer and is further fuzzed to avoid
                inadvertent synchronizations.
```
