---
title: "The kernel's command-line parameters: nofxsr"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=nofxsr,-%5BBUGS%3DX86%2D32%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: nofxsr

```
nofxsr          [BUGS=X86-32] Disables x86 floating point extended
                register save and restore. The kernel will only save
                legacy floating-point registers on task switch.
```
