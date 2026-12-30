---
title: "The kernel's command-line parameters: checkreqprot="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=checkreqprot%3D,-%5BSELINUX%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: checkreqprot=

```
checkreqprot=   [SELINUX] Set initial checkreqprot flag value.
                Format: { "0" | "1" }
                See security/selinux/Kconfig help text.
                0 -- check protection applied by kernel (includes
                        any implied execute protection).
                1 -- check protection requested by application.
                Default value is set via a kernel config option.
                Value can be changed at runtime via
                        /sys/fs/selinux/checkreqprot.
                Setting checkreqprot to 1 is deprecated.
```
