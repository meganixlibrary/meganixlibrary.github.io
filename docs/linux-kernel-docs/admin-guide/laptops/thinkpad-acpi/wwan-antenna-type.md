---
title: "ThinkPad ACPI Extras Driver: WWAN Antenna type"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/laptops/thinkpad-acpi.html#wwan-antenna-type"
license: "GPL-2.0-only"
part_of: "admin-guide/laptops/thinkpad-acpi.md"
---

# ThinkPad ACPI Extras Driver: WWAN Antenna type

sysfs: wwan_antenna_type

On some newer Thinkpads we need to set SAR value based on the antenna type. This interface will be used by userspace to get the antenna type and set the corresponding SAR value, as is required for FCC certification.

The available commands are:

```
cat /sys/devices/platform/thinkpad_acpi/wwan_antenna_type
```

Currently 2 antenna types are supported as mentioned below: - type a - type b

The property is read-only. If the platform doesn't have support the sysfs class is not created.
