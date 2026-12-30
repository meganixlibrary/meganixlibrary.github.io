---
title: "The kernel's command-line parameters: maxcpus="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=maxcpus%3D,-%5BSMP%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: maxcpus=

```
maxcpus=        [SMP,EARLY] Maximum number of processors that an SMP kernel
                will bring up during bootup.  maxcpus=n : n >= 0 limits
                the kernel to bring up 'n' processors. Surely after
                bootup you can bring up the other plugged cpu by executing
                "echo 1 > /sys/devices/system/cpu/cpuX/online". So maxcpus
                only takes effect during system bootup.
                While n=0 is a special case, it is equivalent to "nosmp",
                which also disables the IO APIC.
```
