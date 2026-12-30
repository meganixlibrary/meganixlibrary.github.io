---
title: "The kernel's command-line parameters: log_buf_len="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=log_buf_len%3Dn%5BKMG%5D,-%5BKNL%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: log_buf_len=

```
log_buf_len=n[KMG] [KNL,EARLY]
                Sets the size of the printk ring buffer, in bytes.
                n must be a power of two and greater than the
                minimal size. The minimal size is defined by
                LOG_BUF_SHIFT kernel config parameter. There
                is also CONFIG_LOG_CPU_MAX_BUF_SHIFT config
                parameter that allows to increase the default size
                depending on the number of CPUs. See init/Kconfig
                for more details.
```
