---
title: "The kernel's command-line parameters: printk.devkmsg="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=printk.devkmsg%3D%7Bon%2Coff%2Cratelimit%7D,-Control"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: printk.devkmsg=

```
printk.devkmsg={on,off,ratelimit}
                Control writing to /dev/kmsg.
                on - unlimited logging to /dev/kmsg from userspace
                off - logging to /dev/kmsg disabled
                ratelimit - ratelimit the logging
                Default: ratelimit
```
