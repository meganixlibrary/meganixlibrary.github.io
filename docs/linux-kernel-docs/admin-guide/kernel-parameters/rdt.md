---
title: "The kernel's command-line parameters: rdt="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rdt%3D,-%5BHW%2CX86%2CRDT%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rdt=

```
rdt=            [HW,X86,RDT]
                Turn on/off individual RDT features. List is:
                cmt, mbmtotal, mbmlocal, l3cat, l3cdp, l2cat, l2cdp,
                mba, smba, bmec, abmc.
                E.g. to turn on cmt and turn off mba use:
                        rdt=cmt,!mba
```
