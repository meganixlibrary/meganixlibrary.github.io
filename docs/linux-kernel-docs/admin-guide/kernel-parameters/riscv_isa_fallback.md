---
title: "The kernel's command-line parameters: riscv_isa_fallback"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=riscv_isa_fallback,-%5BRISCV%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: riscv_isa_fallback

```
riscv_isa_fallback [RISCV,EARLY]
                When CONFIG_RISCV_ISA_FALLBACK is not enabled, permit
                falling back to detecting extension support by parsing
                "riscv,isa" property on devicetree systems when the
                replacement properties are not found. See the Kconfig
                entry for RISCV_ISA_FALLBACK.
```
