---
title: "The kernel's command-line parameters: kho="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=kho%3D,-%5BKEXEC%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: kho=

```
kho=            [KEXEC,EARLY]
                Format: { "0" | "1" | "off" | "on" | "y" | "n" }
                Enables or disables Kexec HandOver.
                "0" | "off" | "n" - kexec handover is disabled
                "1" | "on" | "y" - kexec handover is enabled
```
