---
title: "The kernel's command-line parameters: kgdbdbgp="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=kgdbdbgp%3D,-%5BKGDB%2CHW%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: kgdbdbgp=

```
kgdbdbgp=       [KGDB,HW,EARLY] kgdb over EHCI usb debug port.
                Format: <Controller#>[,poll interval]
                The controller # is the number of the ehci usb debug
                port as it is probed via PCI.  The poll interval is
                optional and is the number seconds in between
                each poll cycle to the debug port in case you need
                the functionality for interrupting the kernel with
                gdb or control-c on the dbgp connection.  When
                not using this parameter you use sysrq-g to break into
                the kernel debugger.
```
