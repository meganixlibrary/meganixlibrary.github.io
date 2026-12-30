---
title: "The kernel's command-line parameters: rcutorture.nreaders="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcutorture.nreaders%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcutorture.nreaders=

```
rcutorture.nreaders= [KNL]
                Set number of RCU readers.  The value -1 selects
                N-1, where N is the number of CPUs.  A value
                "n" less than -1 selects N-n-2, where N is again
                the number of CPUs.  For example, -2 selects N
                (the number of CPUs), -3 selects N+1, and so on.
```
