---
title: "The kernel's command-line parameters: noexec32"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=noexec32,-%5BX86%2D64%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: noexec32

```
noexec32        [X86-64]
                This affects only 32-bit executables.
                noexec32=on: enable non-executable mappings (default)
                        read doesn't imply executable mappings
                noexec32=off: disable non-executable mappings
                        read implies executable mappings
```
