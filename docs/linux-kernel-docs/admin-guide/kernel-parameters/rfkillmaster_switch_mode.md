---
title: "The kernel's command-line parameters: rfkill.master_switch_mode="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rfkill.master_switch_mode%3D,-0"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rfkill.master_switch_mode=

```
rfkill.master_switch_mode=
        0       The "airplane mode" button does nothing.
        1       The "airplane mode" button toggles between everything
                blocked and the previous configuration.
        2       The "airplane mode" button toggles between everything
                blocked and everything unblocked.
```
