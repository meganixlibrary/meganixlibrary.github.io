---
title: "The kernel's command-line parameters: rcupdate.rcu_tasks_trace_lazy_ms="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcupdate.rcu_tasks_trace_lazy_ms%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcupdate.rcu_tasks_trace_lazy_ms=

```
rcupdate.rcu_tasks_trace_lazy_ms= [KNL]
                Set timeout in milliseconds RCU Tasks
                Trace asynchronous callback batching for
                call_rcu_tasks_trace().  A negative value
                will take the default.  A value of zero will
                disable batching.  Batching is always disabled
                for synchronize_rcu_tasks_trace().
```
