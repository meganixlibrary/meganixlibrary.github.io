---
title: "The kernel's command-line parameters: xive.store-eoi="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=xive.store%2Deoi%3Doff,-%5BPPC%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: xive.store-eoi=

```
xive.store-eoi=off      [PPC]
                By default on POWER10 and above, the kernel will use
                stores for EOI handling when the XIVE interrupt mode
                is active. This option allows the XIVE driver to use
                loads instead, as on POWER9.
```
