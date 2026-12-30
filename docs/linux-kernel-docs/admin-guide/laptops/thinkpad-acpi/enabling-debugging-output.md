---
title: "ThinkPad ACPI Extras Driver: Enabling debugging output"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/laptops/thinkpad-acpi.html#enabling-debugging-output"
license: "GPL-2.0-only"
part_of: "admin-guide/laptops/thinkpad-acpi.md"
---

# ThinkPad ACPI Extras Driver: Enabling debugging output

The module takes a debug parameter which can be used to selectively enable various classes of debugging output, for example:

```
modprobe thinkpad_acpi debug=0xffff
```

will enable all debugging output classes. It takes a bitmask, so to enable more than one output class, just add their values.

> | Debug bitmask | Description |
> |----|----|
> | 0x8000 | Disclose PID of userspace programs accessing some functions of the driver |
> | 0x0001 | Initialization and probing |
> | 0x0002 | Removal |
> | 0x0004 | RF Transmitter control (RFKILL) (bluetooth, WWAN, UWB...) |
> | 0x0008 | HKEY event interface, hotkeys |
> | 0x0010 | Fan control |
> | 0x0020 | Backlight brightness |
> | 0x0040 | Audio mixer/volume control |

There is also a kernel build option to enable more debugging information, which may be necessary to debug driver problems.

The level of debugging information output by the driver can be changed at runtime through sysfs, using the driver attribute debug_level. The attribute takes the same bitmask as the debug module parameter above.
