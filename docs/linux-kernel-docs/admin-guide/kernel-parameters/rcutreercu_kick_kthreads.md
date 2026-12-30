---
title: "The kernel's command-line parameters: rcutree.rcu_kick_kthreads="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcutree.rcu_kick_kthreads%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcutree.rcu_kick_kthreads=

```
rcutree.rcu_kick_kthreads= [KNL]
                Cause the grace-period kthread to get an extra
                wake_up() if it sleeps three times longer than
                it should at force-quiescent-state time.
                This wake_up() will be accompanied by a
                WARN_ONCE() splat and an ftrace_dump().
```
