---
title: "The kernel's command-line parameters: panic="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=panic%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: panic=

```
panic=          [KNL] Kernel behaviour on panic: delay <timeout>
                timeout > 0: seconds before rebooting
                timeout = 0: wait forever
                timeout < 0: reboot immediately
                Format: <timeout>
```
