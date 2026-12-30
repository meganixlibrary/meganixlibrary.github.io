---
title: "The kernel's command-line parameters: vmalloc="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=vmalloc%3Dnn%5BKMG%5D,-%5BKNL%2CBOOT%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: vmalloc=

```
vmalloc=nn[KMG] [KNL,BOOT,EARLY] Forces the vmalloc area to have an
                exact size of <nn>. This can be used to increase
                the minimum size (128MB on x86, arm32 platforms).
                It can also be used to decrease the size and leave more room
                for directly mapped kernel RAM. Note that this parameter does
                not exist on many other platforms (including arm64, alpha,
                loongarch, arc, csky, hexagon, microblaze, mips, nios2, openrisc,
                parisc, m64k, powerpc, riscv, sh, um, xtensa, s390, sparc).
```
