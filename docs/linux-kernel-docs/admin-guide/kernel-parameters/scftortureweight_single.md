---
title: "The kernel's command-line parameters: scftorture.weight_single="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=scftorture.weight_single%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: scftorture.weight_single=

```
scftorture.weight_single= [KNL]
                The probability weighting to use for the
                smp_call_function_single() function with a zero
                "wait" parameter.  A value of -1 selects the
                default if all other weights are -1.  However,
                if at least one weight has some other value, a
                value of -1 will instead select a weight of zero.
```
