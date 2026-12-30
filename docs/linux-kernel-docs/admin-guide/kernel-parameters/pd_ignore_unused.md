---
title: "The kernel's command-line parameters: pd_ignore_unused"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=pd_ignore_unused,-%5BPM%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: pd_ignore_unused

```
pd_ignore_unused
                [PM]
                Keep all power-domains already enabled by bootloader on,
                even if no driver has claimed them. This is useful
                for debug and development, but should not be
                needed on a platform with proper driver support.
```
