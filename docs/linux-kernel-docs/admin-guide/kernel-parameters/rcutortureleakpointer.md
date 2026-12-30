---
title: "The kernel's command-line parameters: rcutorture.leakpointer="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcutorture.leakpointer%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcutorture.leakpointer=

```
rcutorture.leakpointer= [KNL]
                Leak an RCU-protected pointer out of the reader.
                This can of course result in splats, and is
                intended to test the ability of things like
                CONFIG_RCU_STRICT_GRACE_PERIOD=y to detect
                such leaks.
```
