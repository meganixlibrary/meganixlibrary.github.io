---
title: "The kernel's command-line parameters: oops="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=oops%3Dpanic,-%5BKNL%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: oops=

```
oops=panic      [KNL,EARLY]
                Always panic on oopses. Default is to just kill the
                process, but there is a small probability of
                deadlocking the machine.
                This will also cause panics on machine check exceptions.
                Useful together with panic=30 to trigger a reboot.
```
