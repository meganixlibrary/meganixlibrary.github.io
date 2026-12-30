---
title: "The kernel's command-line parameters: irqchip.riscv_imsic_noipi"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=irqchip.riscv_imsic_noipi,-%5BRISC%2DV%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: irqchip.riscv_imsic_noipi

```
irqchip.riscv_imsic_noipi
                [RISC-V,EARLY]
                Force the kernel to not use IMSIC software injected MSIs
                as IPIs. Intended for system where IMSIC is trap-n-emulated,
                and thus want to reduce MMIO traps when triggering IPIs
                to multiple harts.
```
