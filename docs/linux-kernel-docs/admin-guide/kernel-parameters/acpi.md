---
title: "The kernel's command-line parameters: acpi="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=acpi%3D,-%5BHW%2CACPI%2CX86%2CARM64%2CRISCV64%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: acpi=

```
acpi=           [HW,ACPI,X86,ARM64,RISCV64,EARLY]
                Advanced Configuration and Power Interface
                Format: { force | on | off | strict | noirq | rsdt |
                          copy_dsdt | nospcr }
                force -- enable ACPI if default was off
                on -- enable ACPI but allow fallback to DT [arm64,riscv64]
                off -- disable ACPI if default was on
                noirq -- do not use ACPI for IRQ routing
                strict -- Be less tolerant of platforms that are not
                        strictly ACPI specification compliant.
                rsdt -- prefer RSDT over (default) XSDT
                copy_dsdt -- copy DSDT to memory
                nocmcff -- Disable firmware first mode for corrected
                errors. This disables parsing the HEST CMC error
                source to check if firmware has set the FF flag. This
                may result in duplicate corrected error reports.
                nospcr -- disable console in ACPI SPCR table as
                        default _serial_ console on ARM64
                For ARM64, ONLY "acpi=off", "acpi=on", "acpi=force" or
                "acpi=nospcr" are available
                For RISCV64, ONLY "acpi=off", "acpi=on" or "acpi=force"
                are available

                See also Documentation/power/runtime_pm.rst, pci=noacpi
```
