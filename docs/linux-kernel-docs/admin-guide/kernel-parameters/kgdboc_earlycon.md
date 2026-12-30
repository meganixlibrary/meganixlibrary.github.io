---
title: "The kernel's command-line parameters: kgdboc_earlycon="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=kgdboc_earlycon%3D,-%5BKGDB%2CHW%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: kgdboc_earlycon=

```
kgdboc_earlycon=        [KGDB,HW,EARLY]
                If the boot console provides the ability to read
                characters and can work in polling mode, you can use
                this parameter to tell kgdb to use it as a backend
                until the normal console is registered. Intended to
                be used together with the kgdboc parameter which
                specifies the normal console to transition to.

                The name of the early console should be specified
                as the value of this parameter. Note that the name of
                the early console might be different than the tty
                name passed to kgdboc. It's OK to leave the value
                blank and the first boot console that implements
                read() will be picked.
```
