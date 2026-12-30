---
title: "The kernel's command-line parameters: ivrs_acpihid"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=ivrs_acpihid,-%5BHW%2CX86%2D64%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: ivrs_acpihid

```
ivrs_acpihid    [HW,X86-64]
                Provide an override to the ACPI-HID:UID<->DEVICE-ID
                mapping provided in the IVRS ACPI table.
                By default, PCI segment is 0, and can be omitted.

                For example, to map UART-HID:UID AMD0020:0 to
                PCI segment 0x1 and PCI device ID 00:14.5,
                write the parameter as:
                        ivrs_acpihid=AMD0020:0@0001:00:14.5

                Deprecated formats:
                * To map UART-HID:UID AMD0020:0 to PCI segment is 0,
                  PCI device ID 00:14.5, write the parameter as:
                        ivrs_acpihid[00:14.5]=AMD0020:0
                * To map UART-HID:UID AMD0020:0 to PCI segment 0x1 and
                  PCI device ID 00:14.5, write the parameter as:
                        ivrs_acpihid[0001:00:14.5]=AMD0020:0
```
