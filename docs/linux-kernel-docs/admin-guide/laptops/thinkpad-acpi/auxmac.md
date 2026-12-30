---
title: "ThinkPad ACPI Extras Driver: Auxmac"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/laptops/thinkpad-acpi.html#auxmac"
license: "GPL-2.0-only"
part_of: "admin-guide/laptops/thinkpad-acpi.md"
---

# ThinkPad ACPI Extras Driver: Auxmac

sysfs: auxmac

Some newer Thinkpads have a feature called MAC Address Pass-through. This feature is implemented by the system firmware to provide a system unique MAC, that can override a dock or USB ethernet dongle MAC, when connected to a network. This property enables user-space to easily determine the MAC address if the feature is enabled.

The values of this auxiliary MAC are:

> cat /sys/devices/platform/thinkpad_acpi/auxmac

If the feature is disabled, the value will be 'disabled'.

This property is read-only.
