---
title: "The kernel's command-line parameters: acpi_backlight="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=acpi_backlight%3D,-%5BHW%2CACPI%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: acpi_backlight=

```
acpi_backlight= [HW,ACPI]
                { vendor | video | native | none }
                If set to vendor, prefer vendor-specific driver
                (e.g. thinkpad_acpi, sony_acpi, etc.) instead
                of the ACPI video.ko driver.
                If set to video, use the ACPI video.ko driver.
                If set to native, use the device's native backlight mode.
                If set to none, disable the ACPI backlight interface.
```
