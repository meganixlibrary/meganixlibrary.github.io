---
title: "The kernel's command-line parameters: memory_corruption_check="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=memory_corruption_check%3D0%2F1,-%5BX86%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: memory_corruption_check=

```
memory_corruption_check=0/1 [X86,EARLY]
                Some BIOSes seem to corrupt the first 64k of
                memory when doing things like suspend/resume.
                Setting this option will scan the memory
                looking for corruption.  Enabling this will
                both detect corruption and prevent the kernel
                from using the memory being corrupted.
                However, it's intended as a diagnostic tool; if
                repeatable BIOS-originated corruption always
                affects the same memory, you can use memmap=
                to prevent the kernel from using that memory.
```
