---
title: "The kernel's command-line parameters: acpi.debug_layer=, acpi.debug_level="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=acpi.debug_layer%3D,-%5BHW%2CACPI%2CACPI_DEBUG%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: acpi.debug_layer=, acpi.debug_level=

```
acpi.debug_layer=       [HW,ACPI,ACPI_DEBUG]
acpi.debug_level=       [HW,ACPI,ACPI_DEBUG]
                Format: <int>
                CONFIG_ACPI_DEBUG must be enabled to produce any ACPI
                debug output.  Bits in debug_layer correspond to a
                _COMPONENT in an ACPI source file, e.g.,
                    #define _COMPONENT ACPI_EVENTS
                Bits in debug_level correspond to a level in
                ACPI_DEBUG_PRINT statements, e.g.,
                    ACPI_DEBUG_PRINT((ACPI_DB_INFO, ...
                The debug_level mask defaults to "info".  See
                Documentation/firmware-guide/acpi/debug.rst for more information about
                debug layers and levels.

                Enable processor driver info messages:
                    acpi.debug_layer=0x20000000
                Enable AML "Debug" output, i.e., stores to the Debug
                object while interpreting AML:
                    acpi.debug_layer=0xffffffff acpi.debug_level=0x2
                Enable all messages related to ACPI hardware:
                    acpi.debug_layer=0x2 acpi.debug_level=0xffffffff

                Some values produce so much output that the system is
                unusable.  The "log_buf_len" parameter may be useful
                if you need to capture more output.
```
