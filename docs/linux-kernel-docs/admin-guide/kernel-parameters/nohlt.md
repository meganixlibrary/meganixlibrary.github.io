---
title: "The kernel's command-line parameters: nohlt"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=nohlt,-%5BARM%2CARM64%2CMICROBLAZE%2CMIPS%2CPPC%2CRISCV%2CSH%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: nohlt

```
nohlt           [ARM,ARM64,MICROBLAZE,MIPS,PPC,RISCV,SH] Forces the kernel to
                busy wait in do_idle() and not use the arch_cpu_idle()
                implementation; requires CONFIG_GENERIC_IDLE_POLL_SETUP
                to be effective. This is useful on platforms where the
                sleep(SH) or wfi(ARM,ARM64) instructions do not work
                correctly or when doing power measurements to evaluate
                the impact of the sleep instructions. This is also
                useful when using JTAG debugger.
```
