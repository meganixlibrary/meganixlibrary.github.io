---
title: "The kernel's command-line parameters: ivrs_ioapic"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=ivrs_ioapic,-%5BHW%2CX86%2D64%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: ivrs_ioapic

```
ivrs_ioapic     [HW,X86-64]
                Provide an override to the IOAPIC-ID<->DEVICE-ID
                mapping provided in the IVRS ACPI table.
                By default, PCI segment is 0, and can be omitted.

                For example, to map IOAPIC-ID decimal 10 to
                PCI segment 0x1 and PCI device 00:14.0,
                write the parameter as:
                        ivrs_ioapic=10@0001:00:14.0

                Deprecated formats:
                * To map IOAPIC-ID decimal 10 to PCI device 00:14.0
                  write the parameter as:
                        ivrs_ioapic[10]=00:14.0
                * To map IOAPIC-ID decimal 10 to PCI segment 0x1 and
                  PCI device 00:14.0 write the parameter as:
                        ivrs_ioapic[10]=0001:00:14.0
```
