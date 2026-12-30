---
title: "The kernel's command-line parameters: regulator_ignore_unused"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=regulator_ignore_unused,-%5BREGULATOR%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: regulator_ignore_unused

```
regulator_ignore_unused
                [REGULATOR]
                Prevents regulator framework from disabling regulators
                that are unused, due no driver claiming them. This may
                be useful for debug and development, but should not be
                needed on a platform with proper driver support.
```
