---
title: "The kernel's command-line parameters: rcutree.jiffies_till_sched_qs="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcutree.jiffies_till_sched_qs%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcutree.jiffies_till_sched_qs=

```
rcutree.jiffies_till_sched_qs= [KNL]
                Set required age in jiffies for a
                given grace period before RCU starts
                soliciting quiescent-state help from
                rcu_note_context_switch() and cond_resched().
                If not specified, the kernel will calculate
                a value based on the most recent settings
                of rcutree.jiffies_till_first_fqs
                and rcutree.jiffies_till_next_fqs.
                This calculated value may be viewed in
                rcutree.jiffies_to_sched_qs.  Any attempt to set
                rcutree.jiffies_to_sched_qs will be cheerfully
                overwritten.
```
