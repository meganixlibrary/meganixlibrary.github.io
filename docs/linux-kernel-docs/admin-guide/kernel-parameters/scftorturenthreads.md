---
title: "The kernel's command-line parameters: scftorture.nthreads="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=scftorture.nthreads%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: scftorture.nthreads=

```
scftorture.nthreads= [KNL]
                Number of kthreads to spawn to invoke the
                smp_call_function() family of functions.
                The default of -1 specifies a number of kthreads
                equal to the number of CPUs.
```
