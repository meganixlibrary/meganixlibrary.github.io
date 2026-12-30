---
title: "The kernel's command-line parameters: scftorture.weight_many="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=scftorture.weight_many%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: scftorture.weight_many=

```
scftorture.weight_many= [KNL]
                The probability weighting to use for the
                smp_call_function_many() function with a zero
                "wait" parameter.  See weight_single.
                Note well that setting a high probability for
                this weighting can place serious IPI load
                on the system.
```
