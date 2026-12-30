---
title: "The kernel's command-line parameters: acpi_mask_gpe="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=acpi_mask_gpe%3D,-%5BHW%2CACPI%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: acpi_mask_gpe=

```
acpi_mask_gpe=  [HW,ACPI]
                Due to the existence of _Lxx/_Exx, some GPEs triggered
                by unsupported hardware/firmware features can result in
                GPE floodings that cannot be automatically disabled by
                the GPE dispatcher.
                This facility can be used to prevent such uncontrolled
                GPE floodings.
                Format: <byte> or <bitmap-list>
```
