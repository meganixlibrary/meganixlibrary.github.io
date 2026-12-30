---
title: "The kernel's command-line parameters: efivar_ssdt="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=efivar_ssdt%3D,-%5BEFI%3B"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: efivar_ssdt=

```
efivar_ssdt=    [EFI; X86] Name of an EFI variable that contains an SSDT
                that is to be dynamically loaded by Linux. If there are
                multiple variables with the same name but with different
                vendor GUIDs, all of them will be loaded. See
                Documentation/admin-guide/acpi/ssdt-overlays.rst for details.
```
