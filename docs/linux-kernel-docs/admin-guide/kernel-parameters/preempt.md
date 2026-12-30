---
title: "The kernel's command-line parameters: preempt="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=preempt%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: preempt=

```
preempt=        [KNL]
                Select preemption mode if you have CONFIG_PREEMPT_DYNAMIC
                none - Limited to cond_resched() calls
                voluntary - Limited to cond_resched() and might_sleep() calls
                full - Any section that isn't explicitly preempt disabled
                       can be preempted anytime.  Tasks will also yield
                       contended spinlocks (if the critical section isn't
                       explicitly preempt disabled beyond the lock itself).
                lazy - Scheduler controlled. Similar to full but instead
                       of preempting the task immediately, the task gets
                       one HZ tick time to yield itself before the
                       preemption will be forced. One preemption is when the
                       task returns to user space.
```
