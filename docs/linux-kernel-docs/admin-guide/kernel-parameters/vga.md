---
title: "The kernel's command-line parameters: vga="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=vga%3D,-%5BBOOT%2CX86%2D32%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: vga=

```
vga=            [BOOT,X86-32] Select a particular video mode
                See Documentation/arch/x86/boot.rst and
                Documentation/admin-guide/svga.rst.
                Use vga=ask for menu.
                This is actually a boot loader parameter; the value is
                passed to the kernel using a special protocol.
```
