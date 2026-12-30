---
title: "The kernel's command-line parameters: resume_offset="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=resume_offset%3D,-%5BSWSUSP%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: resume_offset=

```
resume_offset=  [SWSUSP]
                Specify the offset from the beginning of the partition
                given by "resume=" at which the swap header is located,
                in <PAGE_SIZE> units (needed only for swap files).
                See  Documentation/power/swsusp-and-swap-files.rst
```
