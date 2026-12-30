---
title: "The kernel's command-line parameters: noxsaveopt"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=noxsaveopt,-%5BX86%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: noxsaveopt

```
noxsaveopt      [X86] Disables xsaveopt used in saving x86 extended
                register states. The kernel will fall back to use
                xsave to save the states. By using this parameter,
                performance of saving the states is degraded because
                xsave doesn't support modified optimization while
                xsaveopt supports it on xsaveopt enabled systems.
```
