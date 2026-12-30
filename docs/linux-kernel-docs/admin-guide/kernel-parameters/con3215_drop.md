---
title: "The kernel's command-line parameters: con3215_drop="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=con3215_drop%3D,-%5BS390%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: con3215_drop=

```
con3215_drop=   [S390,EARLY] 3215 console drop mode.
                Format: y|n|Y|N|1|0
                When set to true, drop data on the 3215 console when
                the console buffer is full. In this case the
                operator using a 3270 terminal emulator (for example
                x3270) does not have to enter the clear key for the
                console output to advance and the kernel to continue.
                This leads to a much faster boot time when a 3270
                terminal emulator is active. If no 3270 terminal
                emulator is used, this parameter has no effect.
```
