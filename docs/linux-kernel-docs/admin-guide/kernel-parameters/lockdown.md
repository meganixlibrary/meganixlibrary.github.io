---
title: "The kernel's command-line parameters: lockdown="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=lockdown%3D,-%5BSECURITY%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: lockdown=

```
lockdown=       [SECURITY,EARLY]
                { integrity | confidentiality }
                Enable the kernel lockdown feature. If set to
                integrity, kernel features that allow userland to
                modify the running kernel are disabled. If set to
                confidentiality, kernel features that allow userland
                to extract confidential information from the kernel
                are also disabled.
```
