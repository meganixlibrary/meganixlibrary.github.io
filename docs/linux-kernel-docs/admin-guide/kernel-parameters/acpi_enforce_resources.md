---
title: "The kernel's command-line parameters: acpi_enforce_resources="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=acpi_enforce_resources%3D,-%5BACPI%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: acpi_enforce_resources=

```
acpi_enforce_resources= [ACPI]
                { strict | lax | no }
                Check for resource conflicts between native drivers
                and ACPI OperationRegions (SystemIO and SystemMemory
                only). IO ports and memory declared in ACPI might be
                used by the ACPI subsystem in arbitrary AML code and
                can interfere with legacy drivers.
                strict (default): access to resources claimed by ACPI
                is denied; legacy drivers trying to access reserved
                resources will fail to bind to device using them.
                lax: access to resources claimed by ACPI is allowed;
                legacy drivers trying to access reserved resources
                will bind successfully but a warning message is logged.
                no: ACPI OperationRegions are not marked as reserved,
                no further checks are performed.
```
