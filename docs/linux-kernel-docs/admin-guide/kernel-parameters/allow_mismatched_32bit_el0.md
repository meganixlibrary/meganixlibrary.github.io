---
title: "The kernel's command-line parameters: allow_mismatched_32bit_el0"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=allow_mismatched_32bit_el0,-%5BARM64%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: allow_mismatched_32bit_el0

```
allow_mismatched_32bit_el0 [ARM64,EARLY]
                Allow execve() of 32-bit applications and setting of the
                PER_LINUX32 personality on systems where only a strict
                subset of the CPUs support 32-bit EL0. When this
                parameter is present, the set of CPUs supporting 32-bit
                EL0 is indicated by /sys/devices/system/cpu/aarch32_el0
                and hot-unplug operations may be restricted.

                See Documentation/arch/arm64/asymmetric-32bit.rst for more
                information.
```
