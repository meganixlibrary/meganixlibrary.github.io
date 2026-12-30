---
title: "The kernel's command-line parameters: rcutorture.fwd_progress="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcutorture.fwd_progress%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcutorture.fwd_progress=

```
rcutorture.fwd_progress= [KNL]
                Specifies the number of kthreads to be used
                for  RCU grace-period forward-progress testing
                for the types of RCU supporting this notion.
                Defaults to 1 kthread, values less than zero or
                greater than the number of CPUs cause the number
                of CPUs to be used.
```
