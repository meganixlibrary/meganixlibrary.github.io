---
title: "The kernel's command-line parameters: acpi_rev_override"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=acpi_rev_override,-%5BACPI%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: acpi_rev_override

```
acpi_rev_override [ACPI] Override the _REV object to return 5 (instead
                of 2 which is mandated by ACPI 6) as the supported ACPI
                specification revision (when using this switch, it may
                be necessary to carry out a cold reboot _twice_ in a
                row to make it take effect on the platform firmware).
```
