---
title: "The kernel's command-line parameters: uhci-hcd.ignore_oc="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=uhci%2Dhcd.ignore_oc%3D,-%5BUSB%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: uhci-hcd.ignore_oc=

```
uhci-hcd.ignore_oc=
                [USB] Ignore overcurrent events (default N).
                Some badly-designed motherboards generate lots of
                bogus events, for ports that aren't wired to
                anything.  Set this parameter to avoid log spamming.
                Note that genuine overcurrent events won't be
                reported either.
```
