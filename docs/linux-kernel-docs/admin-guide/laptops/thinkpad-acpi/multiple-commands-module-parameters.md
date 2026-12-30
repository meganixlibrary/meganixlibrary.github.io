---
title: "ThinkPad ACPI Extras Driver: Multiple Commands, Module Parameters"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/laptops/thinkpad-acpi.html#multiple-commands-module-parameters"
license: "GPL-2.0-only"
part_of: "admin-guide/laptops/thinkpad-acpi.md"
---

# ThinkPad ACPI Extras Driver: Multiple Commands, Module Parameters

Multiple commands can be written to the proc files in one shot by separating them with commas, for example:

```
echo enable,0xffff > /proc/acpi/ibm/hotkey
echo lcd_disable,crt_enable > /proc/acpi/ibm/video
```

Commands can also be specified when loading the thinkpad-acpi module, for example:

```
modprobe thinkpad_acpi hotkey=enable,0xffff video=auto_disable
```
