---
title: "The kernel's command-line parameters: rdrand="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rdrand%3D,-%5BX86%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rdrand=

```
rdrand=         [X86,EARLY]
                force - Override the decision by the kernel to hide the
                        advertisement of RDRAND support (this affects
                        certain AMD processors because of buggy BIOS
                        support, specifically around the suspend/resume
                        path).
```
