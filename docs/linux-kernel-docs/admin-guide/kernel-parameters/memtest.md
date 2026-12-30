---
title: "The kernel's command-line parameters: memtest="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=memtest%3D,-%5BKNL%2CX86%2CARM%2CM68K%2CPPC%2CRISCV%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: memtest=

```
memtest=        [KNL,X86,ARM,M68K,PPC,RISCV,EARLY] Enable memtest
                Format: <integer>
                default : 0 <disable>
                Specifies the number of memtest passes to be
                performed. Each pass selects another test
                pattern from a given set of patterns. Memtest
                fills the memory with this pattern, validates
                memory contents and reserves bad memory
                regions that are detected.
```
