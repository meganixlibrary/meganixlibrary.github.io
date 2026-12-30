---
title: "ThinkPad ACPI Extras Driver: ThinkLight control"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/laptops/thinkpad-acpi.html#thinklight-control"
license: "GPL-2.0-only"
part_of: "admin-guide/laptops/thinkpad-acpi.md"
---

# ThinkPad ACPI Extras Driver: ThinkLight control

procfs: /proc/acpi/ibm/light

sysfs attributes: as per LED class, for the "tpacpi::thinklight" LED

## procfs notes

The ThinkLight status can be read and set through the procfs interface. A few models which do not make the status available will show the ThinkLight status as "unknown". The available commands are:

```
echo on  > /proc/acpi/ibm/light
echo off > /proc/acpi/ibm/light
```

## sysfs notes

The ThinkLight sysfs interface is documented by the LED class documentation, in [Documentation/leds/leds-class.rst](https://www.kernel.org/doc/html/v6.18/leds/leds-class.html). The ThinkLight LED name is "tpacpi::thinklight".

Due to limitations in the sysfs LED class, if the status of the ThinkLight cannot be read or if it is unknown, thinkpad-acpi will report it as "off". It is impossible to know if the status returned through sysfs is valid.
