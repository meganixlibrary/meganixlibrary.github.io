---
title: "The kernel's command-line parameters: elfcorehdr="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=elfcorehdr%3D%5Bsize%5BKMG%5D%40%5Doffset%5BKMG%5D,-%5BPPC%2CSH%2CX86%2CS390%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: elfcorehdr=

```
elfcorehdr=[size[KMG]@]offset[KMG] [PPC,SH,X86,S390,EARLY]
                Specifies physical address of start of kernel core
                image elf header and optionally the size. Generally
                kexec loader will pass this option to capture kernel.
                See Documentation/admin-guide/kdump/kdump.rst for details.
```
