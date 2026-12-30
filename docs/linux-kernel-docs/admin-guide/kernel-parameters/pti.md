---
title: "The kernel's command-line parameters: pti="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=pti%3D,-%5BX86%2D64%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: pti=

```
pti=            [X86-64] Control Page Table Isolation of user and
                kernel address spaces.  Disabling this feature
                removes hardening, but improves performance of
                system calls and interrupts.

                on   - unconditionally enable
                off  - unconditionally disable
                auto - kernel detects whether your CPU model is
                       vulnerable to issues that PTI mitigates

                Not specifying this option is equivalent to pti=auto.
```
