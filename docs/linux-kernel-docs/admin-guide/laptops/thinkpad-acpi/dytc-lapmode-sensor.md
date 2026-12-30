---
title: "ThinkPad ACPI Extras Driver: DYTC Lapmode sensor"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/laptops/thinkpad-acpi.html#dytc-lapmode-sensor"
license: "GPL-2.0-only"
part_of: "admin-guide/laptops/thinkpad-acpi.md"
---

# ThinkPad ACPI Extras Driver: DYTC Lapmode sensor

sysfs: dytc_lapmode

Newer thinkpads and mobile workstations have the ability to determine if the device is in deskmode or lapmode. This feature is used by user space to decide if WWAN transmission can be increased to maximum power and is also useful for understanding the different thermal modes available as they differ between desk and lap mode.

The property is read-only. If the platform doesn't have support the sysfs class is not created.
