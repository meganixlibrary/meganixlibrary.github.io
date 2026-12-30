---
title: "The kernel's command-line parameters: topology="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=topology%3D,-%5BS390%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: topology=

```
topology=       [S390,EARLY]
                Format: {off | on}
                Specify if the kernel should make use of the cpu
                topology information if the hardware supports this.
                The scheduler will make use of this information and
                e.g. base its process migration decisions on it.
                Default is on.
```
