---
title: "The kernel's command-line parameters: memmap="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=memmap%3Dexactmap,-%5BKNL%2CX86%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: memmap=

```
memmap=exactmap [KNL,X86,EARLY] Enable setting of an exact
                E820 memory map, as specified by the user.
                Such memmap=exactmap lines can be constructed based on
                BIOS output or other requirements. See the memmap=nn@ss
                option description.

memmap=nn[KMG]@ss[KMG]
                [KNL, X86,MIPS,XTENSA,EARLY] Force usage of a specific region of memory.
                Region of memory to be used is from ss to ss+nn.
                If @ss[KMG] is omitted, it is equivalent to mem=nn[KMG],
                which limits max address to nn[KMG].
                Multiple different regions can be specified,
                comma delimited.
                Example:
                        memmap=100M@2G,100M#3G,1G!1024G

memmap=nn[KMG]#ss[KMG]
                [KNL,ACPI,EARLY] Mark specific memory as ACPI data.
                Region of memory to be marked is from ss to ss+nn.

memmap=nn[KMG]$ss[KMG]
                [KNL,ACPI,EARLY] Mark specific memory as reserved.
                Region of memory to be reserved is from ss to ss+nn.
                Example: Exclude memory from 0x18690000-0x1869ffff
                         memmap=64K$0x18690000
                         or
                         memmap=0x10000$0x18690000
                Some bootloaders may need an escape character before '$',
                like Grub2, otherwise '$' and the following number
                will be eaten.

memmap=nn[KMG]!ss[KMG,EARLY]
                [KNL,X86] Mark specific memory as protected.
                Region of memory to be used, from ss to ss+nn.
                The memory region may be marked as e820 type 12 (0xc)
                and is NVDIMM or ADR memory.

memmap=<size>%<offset>-<oldtype>+<newtype>
                [KNL,ACPI,EARLY] Convert memory within the specified region
                from <oldtype> to <newtype>. If "-<oldtype>" is left
                out, the whole region will be marked as <newtype>,
                even if previously unavailable. If "+<newtype>" is left
                out, matching memory will be removed. Types are
                specified as e820 types, e.g., 1 = RAM, 2 = reserved,
                3 = ACPI, 12 = PRAM.
```
