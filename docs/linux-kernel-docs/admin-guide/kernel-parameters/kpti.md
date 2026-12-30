---
title: "The kernel's command-line parameters: kpti="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=kpti%3D,-%5BARM64%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: kpti=

```
kpti=           [ARM64,EARLY] Control page table isolation of
                user and kernel address spaces.
                Default: enabled on cores which need mitigation.
                0: force disabled
                1: force enabled
```
