---
title: "The kernel's command-line parameters: panic_on_taint="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=panic_on_taint%3D,-%5BKNL%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: panic_on_taint=

```
panic_on_taint= [KNL,EARLY]
                Bitmask for conditionally calling panic() in add_taint()
                Format: <hex>[,nousertaint]
                Hexadecimal bitmask representing the set of TAINT flags
                that will cause the kernel to panic when add_taint() is
                called with any of the flags in this set.
                The optional switch "nousertaint" can be utilized to
                prevent userspace forced crashes by writing to sysctl
                /proc/sys/kernel/tainted any flagset matching with the
                bitmask set on panic_on_taint.
                See Documentation/admin-guide/tainted-kernels.rst for
                extra details on the taint flags that users can pick
                to compose the bitmask to assign to panic_on_taint.
```
