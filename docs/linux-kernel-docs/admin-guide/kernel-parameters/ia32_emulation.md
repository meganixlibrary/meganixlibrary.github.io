---
title: "The kernel's command-line parameters: ia32_emulation="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=ia32_emulation%3D,-%5BX86%2D64%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: ia32_emulation=

```
ia32_emulation= [X86-64]
                Format: <bool>
                When true, allows loading 32-bit programs and executing 32-bit
                syscalls, essentially overriding IA32_EMULATION_DEFAULT_DISABLED at
                boot time. When false, unconditionally disables IA32 emulation.
```
