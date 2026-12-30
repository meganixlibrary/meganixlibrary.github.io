---
title: "The kernel's command-line parameters: vdso="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=vdso%3D,-%5BX86%2CSH%2CSPARC%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: vdso=

```
vdso=           [X86,SH,SPARC]
                On X86_32, this is an alias for vdso32=.  Otherwise:

                vdso=1: enable VDSO (the default)
                vdso=0: disable VDSO mapping
```
