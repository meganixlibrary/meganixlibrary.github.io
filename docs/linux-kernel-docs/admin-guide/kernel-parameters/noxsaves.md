---
title: "The kernel's command-line parameters: noxsaves"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=noxsaves,-%5BX86%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: noxsaves

```
noxsaves        [X86] Disables xsaves and xrstors used in saving and
                restoring x86 extended register state in compacted
                form of xsave area. The kernel will fall back to use
                xsaveopt and xrstor to save and restore the states
                in standard form of xsave area. By using this
                parameter, xsave area per process might occupy more
                memory on xsaves enabled systems.
```
