---
title: "The kernel's command-line parameters: enforcing="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=enforcing%3D,-%5BSELINUX%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: enforcing=

```
enforcing=      [SELINUX] Set initial enforcing status.
                Format: {"0" | "1"}
                See security/selinux/Kconfig help text.
                0 -- permissive (log only, no denials).
                1 -- enforcing (deny and log).
                Default value is 0.
                Value can be changed at runtime via
                /sys/fs/selinux/enforce.
```
