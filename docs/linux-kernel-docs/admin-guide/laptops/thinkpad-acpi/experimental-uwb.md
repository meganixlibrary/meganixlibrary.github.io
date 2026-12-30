---
title: "ThinkPad ACPI Extras Driver: EXPERIMENTAL: UWB"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/laptops/thinkpad-acpi.html#experimental-uwb"
license: "GPL-2.0-only"
part_of: "admin-guide/laptops/thinkpad-acpi.md"
---

# ThinkPad ACPI Extras Driver: EXPERIMENTAL: UWB

This feature is considered EXPERIMENTAL because it has not been extensively tested and validated in various ThinkPad models yet. The feature may not work as expected. USE WITH CAUTION! To use this feature, you need to supply the experimental=1 parameter when loading the module.

sysfs rfkill class: switch "tpacpi_uwb_sw"

This feature exports an rfkill controller for the UWB device, if one is present and enabled in the BIOS.

## Sysfs notes

> rfkill controller switch "tpacpi_uwb_sw": refer to [Documentation/driver-api/rfkill.rst](https://www.kernel.org/doc/html/v6.18/driver-api/rfkill.html) for details.
