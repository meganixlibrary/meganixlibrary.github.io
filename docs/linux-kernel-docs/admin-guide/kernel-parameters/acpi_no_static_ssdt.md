---
title: "The kernel's command-line parameters: acpi_no_static_ssdt"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=acpi_no_static_ssdt,-%5BHW%2CACPI%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: acpi_no_static_ssdt

```
acpi_no_static_ssdt     [HW,ACPI,EARLY]
                Disable installation of static SSDTs at early boot time
                By default, SSDTs contained in the RSDT/XSDT will be
                installed automatically and they will appear under
                /sys/firmware/acpi/tables.
                This option turns off this feature.
                Note that specifying this option does not affect
                dynamic table installation which will install SSDT
                tables to /sys/firmware/acpi/tables/dynamic.
```
