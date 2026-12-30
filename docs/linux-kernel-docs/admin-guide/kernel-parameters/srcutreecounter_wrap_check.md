---
title: "The kernel's command-line parameters: srcutree.counter_wrap_check"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=srcutree.counter_wrap_check,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: srcutree.counter_wrap_check

```
srcutree.counter_wrap_check [KNL]
                Specifies how frequently to check for
                grace-period sequence counter wrap for the
                srcu_data structure's ->srcu_gp_seq_needed field.
                The greater the number of bits set in this kernel
                parameter, the less frequently counter wrap will
                be checked for.  Note that the bottom two bits
                are ignored.
```
