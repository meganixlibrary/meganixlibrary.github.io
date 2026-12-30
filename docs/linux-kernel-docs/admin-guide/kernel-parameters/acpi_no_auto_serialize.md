---
title: "The kernel's command-line parameters: acpi_no_auto_serialize"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=acpi_no_auto_serialize,-%5BHW%2CACPI%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: acpi_no_auto_serialize

```
acpi_no_auto_serialize  [HW,ACPI]
                Disable auto-serialization of AML methods
                AML control methods that contain the opcodes to create
                named objects will be marked as "Serialized" by the
                auto-serialization feature.
                This feature is enabled by default.
                This option allows to turn off the feature.
```
