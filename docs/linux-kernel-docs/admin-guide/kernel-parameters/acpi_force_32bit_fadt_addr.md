---
title: "The kernel's command-line parameters: acpi_force_32bit_fadt_addr"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=acpi_force_32bit_fadt_addr,-%5BACPI%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: acpi_force_32bit_fadt_addr

```
acpi_force_32bit_fadt_addr [ACPI,EARLY]
                force FADT to use 32 bit addresses rather than the
                64 bit X_* addresses. Some firmware have broken 64
                bit addresses for force ACPI ignore these and use
                the older legacy 32 bit addresses.
```
